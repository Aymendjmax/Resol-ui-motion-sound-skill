"""Resolui motion-sound: the skill folder as an importable package.

`resolui.scripts.*` holds the command-line tools and `soundkit` the synthesis engine. The console
commands (`resolui-analyze`, `resolui-render`, ...) are thin wrappers around the same `main()`
functions, so the skill and an installed package stay one codebase.
"""

__version__ = "1.0.0"
