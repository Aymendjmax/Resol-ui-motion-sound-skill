"""Console entry points: the same tools as `scripts/*.py`, installed as `resolui-*` commands.

`pip install .` used to produce an empty wheel (no package, no commands), so nothing was importable or
runnable after installing. These wrappers call the script mains in place, which keeps one implementation
for both the skill folder and the installed package.
"""


def analyze(argv=None):
    from resolui.scripts.analyze_video import main
    return main(argv)


def draft(argv=None):
    from resolui.scripts.draft_events import main
    return main(argv)


def render(argv=None):
    from resolui.scripts.render import main
    return main(argv)


def master(argv=None):
    from resolui.scripts.master_mux import main
    return main(argv)


def verify(argv=None):
    from resolui.scripts.verify import main
    return main(argv)
