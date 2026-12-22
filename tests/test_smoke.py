import json, os, shutil, subprocess, sys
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


def test_skill_is_self_contained():
    assert "../" not in open(os.path.join(SK, "SKILL.md"), encoding="utf-8").read()
    for f in ("events.json", "sound_map.md"):
        a, b = (open(os.path.join(d, "examples", "clyro", f), "rb").read() for d in (ROOT, SK))
        assert a == b
