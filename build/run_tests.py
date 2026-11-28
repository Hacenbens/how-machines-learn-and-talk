"""Executes every notebook top to bottom (CPU) and reports errors and timing.

Usage: python run_tests.py [name-filter]
Training loops are shortened via the FAST substitutions so the test runs on a laptop CPU;
the notebooks themselves are unchanged.
"""
import re
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

import os
FAST = [] if os.environ.get("FULL") else [  # (regex, replacement) applied to code cells for the test run only
    (r"^(\s*)max_iters = \d+", r"\1max_iters = 300"),
    (r"^(\s*)eval_iters = \d+", r"\1eval_iters = 20"),
]

root = Path(__file__).parent.parent / "milestones"
flt = sys.argv[1] if len(sys.argv) > 1 else ""
out_dir = Path(__file__).parent / "executed"
out_dir.mkdir(exist_ok=True)
ok = True
for path in sorted(root.glob("*/*.ipynb")):
    if flt not in path.name:
        continue
    nb = nbformat.read(path, as_version=4)
    for c in nb.cells:
        if c.cell_type == "code":
            for pat, rep in FAST:
                c.source = re.sub(pat, rep, c.source, flags=re.M)
    t = time.time()
    try:
        NotebookClient(nb, timeout=900, kernel_name="wsvenv",
                       resources={"metadata": {"path": str(out_dir)}}).execute()
        status = "OK"
    except Exception as e:
        status = "FAIL: " + str(e).strip().splitlines()[-1][:300]
        ok = False
    nbformat.write(nb, out_dir / path.name)
    print(f"{path.name:45s} {status}  ({time.time() - t:.0f}s)")
sys.exit(0 if ok else 1)
