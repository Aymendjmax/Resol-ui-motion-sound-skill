"""`pip install .` must produce a working package, not an empty wheel.

pyproject declared a name, version, licence and dependencies with `packages = []`, so the built wheel had
no code in it: `import resolui` failed and no command was on PATH. The skill folder is the package now,
with console commands that call the same script mains.
"""
import glob, os, subprocess, sys, zipfile
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COMMANDS = ["resolui-analyze", "resolui-draft", "resolui-render", "resolui-master", "resolui-verify"]


@pytest.fixture(scope="module")
def wheel(tmp_path_factory):
    """Build the wheel once, the way a user installs it (build isolation brings a current setuptools)."""
    out = tmp_path_factory.mktemp("dist")
    r = subprocess.run([sys.executable, "-m", "pip", "wheel", "--no-deps", "-w", str(out), ROOT],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"pip wheel failed:\n{r.stderr[-2000:]}"
    wheels = sorted(glob.glob(os.path.join(str(out), "*.whl")))
    assert wheels, "no wheel was built"
    return wheels[0]


@pytest.fixture(scope="module")
def venv(wheel, tmp_path_factory):
    """A clean virtualenv with that wheel installed (system site packages only for numpy/scipy)."""
    path = tmp_path_factory.mktemp("venv")
    subprocess.run([sys.executable, "-m", "venv", "--system-site-packages", str(path)],
                   check=True, capture_output=True)
    py = os.path.join(str(path), "bin", "python")
    r = subprocess.run([py, "-m", "pip", "install", "--quiet", "--no-deps", wheel],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"installing the wheel failed:\n{r.stderr[-2000:]}"
    return path, py


def test_the_wheel_contains_the_engine_and_the_skill(wheel):
    """A wheel with only dist-info in it is the bug this test exists for."""
    names = zipfile.ZipFile(wheel).namelist()
    for expected in ("resolui/__init__.py", "resolui/cli.py", "resolui/scripts/render.py",
                     "resolui/scripts/analyze_video.py", "soundkit/render.py", "soundkit/voices.py",
                     "resolui/palettes/soft_gear.json", "resolui/SKILL.md"):
        assert expected in names, f"{expected} missing from the wheel ({len(names)} files in it)"


def test_the_installed_package_imports(tmp_path, venv):
    _, py = venv
    r = subprocess.run([py, "-c", "import resolui, resolui.cli, resolui.scripts.render, soundkit.render; "
                                  "print(resolui.__version__)"],
                       capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0, f"installed package does not import:\n{r.stderr[-1500:]}"


def test_the_skill_files_ship_with_the_package(tmp_path, venv):
    _, py = venv
    code = ("import os, json, resolui; d = os.path.dirname(resolui.__file__); "
            "print(json.dumps({k: os.path.exists(os.path.join(d, k)) for k in "
            "['SKILL.md', 'references/event-catalog.md', 'palettes/soft_gear.json', 'palettes/glass_minimal.json']}))")
    r = subprocess.run([py, "-c", code], capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0, r.stderr[-1500:]
    import json as _json
    found = _json.loads(r.stdout.strip())
    assert all(found.values()), f"missing package data: {found}"


@pytest.mark.parametrize("command", COMMANDS)
def test_every_command_is_on_path(command, tmp_path, venv):
    path, _ = venv
    exe = os.path.join(str(path), "bin", command)
    assert os.path.exists(exe), f"{command} was not installed"
    r = subprocess.run([exe, "--help"], capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0, f"{command} --help failed:\n{r.stderr[-1200:]}"


def test_installed_render_and_verify_work_from_anywhere(tmp_path, venv):
    """The palette has to be found inside the installed package, not relative to the repo checkout."""
    path, _ = venv
    sheet = tmp_path / "events.json"
    sheet.write_text('{"meta": {"duration": 2.0, "palette": "glass_minimal", "seed": 2026}, '
                     '"events": [{"t": 0.4, "fx": "bell", "db": -20, "note": "D5"}, '
                     '{"t": 1.0, "fx": "pop", "db": -22, "note": "A5"}]}')
    wav = tmp_path / "raw.wav"
    r = subprocess.run([os.path.join(str(path), "bin", "resolui-render"), "--project", str(sheet),
                        "--palette", "glass_minimal", "--out", str(wav)],
                       capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0, f"installed render failed:\n{r.stderr[-1500:]}"
    assert "palette=glass_minimal" in r.stdout, r.stdout
    assert wav.exists() and wav.stat().st_size > 100_000

    r = subprocess.run([os.path.join(str(path), "bin", "resolui-verify"), str(wav)],
                       capture_output=True, text=True, cwd=str(tmp_path))
    assert r.returncode == 0, f"installed verify failed:\n{r.stderr[-1500:]}"
    assert "integrated" in r.stdout and "FLAGS:" in r.stdout, r.stdout
