import json, os, shutil, subprocess, sys, time
import numpy as np
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SK = os.path.join(ROOT, "resolui")
sys.path.insert(0, os.path.join(SK, "scripts"))

from soundkit.notes import hz                      # noqa: E402
from soundkit.render import load_palette, render_project   # noqa: E402

EVENTS = os.path.join(ROOT, "examples", "clyro", "events.json")
PALETTES = ["soft_gear", "glass_minimal", "playful_pop", "premium_dark", "mechanical_tech"]
have_ffmpeg = shutil.which("ffmpeg") and shutil.which("ffprobe")


def test_note_names():
    assert abs(hz("A4") - 440.0) < 1e-6
    assert abs(hz("A4", 12) - 880.0) < 1e-6
    with pytest.raises(ValueError):
        hz("H9")


@pytest.mark.parametrize("name", PALETTES)
def test_palettes_render_clean(name):
    proj = json.load(open(EVENTS, encoding="utf-8"))
    proj["events"] = [e for e in proj["events"] if e["t"] < 6 or e["fx"] in ("typed", "text_burst")][:60]
    proj["meta"]["duration"] = 6.0
    mix = render_project(proj, load_palette(name, os.path.join(SK, "palettes")))
    assert mix.shape[1] == 2 and abs(len(mix) - 6 * 48000) < 5
    assert np.isfinite(mix).all()
    assert 0.02 < np.abs(mix).max() < 2.0


def test_event_sheet_is_deterministic():
    proj = json.load(open(EVENTS, encoding="utf-8")); proj["meta"]["duration"] = 3.0
    proj["events"] = [e for e in proj["events"] if e["t"] < 3][:30]
    pal = load_palette("soft_gear", os.path.join(SK, "palettes"))
    assert np.array_equal(render_project(proj, pal), render_project(proj, pal))


@pytest.mark.skipif(not have_ffmpeg, reason="ffmpeg not installed")
def test_analyze_and_master(tmp_path):
    video = os.path.join(ROOT, "examples", "clyro", "source_silent.mp4")
    out = tmp_path / "an"
    subprocess.run([sys.executable, os.path.join(SK, "scripts", "analyze_video.py"), video, "--out", str(out)], check=True, capture_output=True)
    an = json.load(open(out / "analysis.json"))
    assert abs(an["duration_s"] - 17.48) < 0.2 and an["has_audio"] is False and len(an["motion_peaks"]) >= 10
    raw = tmp_path / "raw.wav"
    subprocess.run([sys.executable, os.path.join(SK, "scripts", "render.py"), "--project", EVENTS, "--out", str(raw)], check=True, capture_output=True)
    final = tmp_path / "final.wav"; mux = tmp_path / "out.mp4"
    r = subprocess.run([sys.executable, os.path.join(SK, "scripts", "master_mux.py"), "--raw", str(raw), "--video", video,
                        "--out-wav", str(final), "--out-video", str(mux), "--lufs", "-16.5"], check=True, capture_output=True, text=True)
    assert "-16." in r.stdout and mux.exists() and mux.stat().st_size > 100_000


@pytest.mark.skipif(not have_ffmpeg, reason="ffmpeg not installed")
def test_master_honours_palette_loudness(tmp_path):
    """A palette's master.lufs is the target; --lufs still overrides it."""
    proj = json.load(open(EVENTS, encoding="utf-8"))
    proj["meta"]["duration"] = 4.0
    proj["meta"]["palette"] = "premium_dark"
    proj["events"] = [e for e in proj["events"] if e["t"] < 4][:20]
    sheet = tmp_path / "events.json"
    json.dump(proj, open(sheet, "w"))
    raw = tmp_path / "raw.wav"
    subprocess.run([sys.executable, os.path.join(SK, "scripts", "render.py"), "--project", str(sheet),
                    "--out", str(raw)], check=True, capture_output=True)

    def master(name, *extra):
        out = tmp_path / name
        r = subprocess.run([sys.executable, os.path.join(SK, "scripts", "master_mux.py"), "--raw", str(raw),
                            "--out-wav", str(out), *extra], check=True, capture_output=True, text=True)
        return out, r.stdout

    def lufs(path):
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true",
                            "-f", "null", "-"], capture_output=True, text=True)
        tail = r.stderr.split("Summary:")[-1]
        return float([l for l in tail.splitlines() if l.strip().startswith("I:")][0].split()[1])

    out, stdout = master("palette.wav", "--palette", "premium_dark")
    assert "palette premium_dark" in stdout
    assert abs(lufs(out) - (-17.0)) < 0.3, f"palette target ignored: {lufs(out)} LUFS"
    out_default, _ = master("default.wav")
    assert abs(lufs(out_default) - (-16.5)) < 0.3
    out_flag, _ = master("flag.wav", "--palette", "premium_dark", "--lufs", "-14")
    assert abs(lufs(out_flag) - (-14.0)) < 0.3, "--lufs must win over the palette"


def test_skill_is_self_contained():
    assert "../" not in open(os.path.join(SK, "SKILL.md"), encoding="utf-8").read()
    for f in ("events.json", "sound_map.md"):
        a, b = (open(os.path.join(d, "examples", "clyro", f), "rb").read() for d in (ROOT, SK))
        assert a == b


def _peak_rss_mb(cmd):
    """Run cmd and sample the child's peak RSS (VmHWM) from /proc. Returns (returncode, peak_mb, stderr)."""
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    peak = 0
    while proc.poll() is None:
        try:
            with open("/proc/%d/status" % proc.pid) as f:
                for line in f:
                    if line.startswith("VmHWM:"):
                        peak = max(peak, int(line.split()[1]) // 1024)
                        break
        except OSError:
            pass
        time.sleep(0.02)
    _, err = proc.communicate()
    return proc.returncode, peak, err.decode("utf-8", "replace")


@pytest.mark.skipif(not have_ffmpeg, reason="ffmpeg not installed")
@pytest.mark.skipif(not os.path.exists("/proc/self/status"), reason="/proc is needed to sample memory")
def test_long_video_analysis_uses_constant_memory(tmp_path):
    """Two minutes of video must not be buffered: memory has to stay flat as the clip gets longer."""
    video = tmp_path / "long.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=size=320x180:rate=30:duration=120",
                    "-pix_fmt", "yuv420p", str(video)], check=True, capture_output=True)
    out = tmp_path / "an"
    rc, peak_mb, err = _peak_rss_mb([sys.executable, os.path.join(SK, "scripts", "analyze_video.py"),
                                     str(video), "--out", str(out)])
    assert rc == 0, err
    an = json.load(open(out / "analysis.json"))
    assert abs(an["duration_s"] - 120) < 0.5
    assert len(an["motion_peaks"]) >= 1
    energy = np.load(out / "motion_energy.npy")
    assert abs(len(energy) - 120 * 30) < 40
    assert peak_mb < 300, f"analyze_video peaked at {peak_mb} MB on a 120 s clip"
