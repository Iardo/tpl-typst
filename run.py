#!/usr/bin/env python3

import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
TASKS = {
    "build": ("compile the documents to PDF, -dip keeps the patch version", ["scripts/dev/build.py"]),
    "init": ("turn a copy of the template into a project, only once", ["scripts/dev/init.py"]),
    "setup": ("fetch or update gui-typst and create the LLM links", ["scripts/dev/setup.py"]),
}

if len(sys.argv) < 2 or sys.argv[1] not in TASKS:
    for name, (description, _) in TASKS.items():
        print(f"{name:<8} {description}")
    sys.exit(0 if len(sys.argv) < 2 else 2)

script, *args = TASKS[sys.argv[1]][1]
sys.exit(subprocess.call([sys.executable, str(REPO / script), *args, *sys.argv[2:]]))
