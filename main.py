"""Desktop/CLI entry point for Macro & Policy Lab.

Double-click the executable to open the GUI; pass arguments to use the CLI.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

import sys

from macro_policy_lab.cli import main

if __name__ == "__main__":
    if len(sys.argv) > 1:
        raise SystemExit(main(sys.argv[1:]))
    from macro_policy_lab.gui import launch
    launch()
