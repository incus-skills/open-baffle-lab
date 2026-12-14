"""Run the FT17H FreeCAD geometry smoke tests in one FreeCAD process.

The pure-Python pytest suite runs first in the workflow's system Python.
This runner then executes both document-level smoke tests in one pinned
FreeCADCmd process, avoiding repeated application startup and kernel loading.
"""
import os
import runpy

TEST_DIR = os.path.dirname(os.path.abspath(__file__))
SUITES = (
    ("motor and carrier-surround", "headless_motor_smoke.py"),
    ("modular assembly and exploded presentations",
     "headless_driver_assembly_smoke.py"),
)

for label, filename in SUITES:
    path = os.path.join(TEST_DIR, filename)
    print("FT17H combined FreeCAD suite: {}".format(label), flush=True)
    runpy.run_path(path, run_name="__main__")

print("FT17H combined FreeCAD geometry suite: PASS", flush=True)
