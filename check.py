"""Offline regression check. Run from this project directory."""
import json, subprocess, sys
from pathlib import Path
import run


def data(name):
    return json.loads(Path(name).read_text())


assert run.plan([(1,'month')]) is None
assert run.plan([(130,'month')]*3+[(130,'week')],1.2)[0]==60477
from test_budget import test_budget
test_budget()
subprocess.run([sys.executable,'run.py'],check=True,stdout=subprocess.DEVNULL)
print("Regression check passed")
