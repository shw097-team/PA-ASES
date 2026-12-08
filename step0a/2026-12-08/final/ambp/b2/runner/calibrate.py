#!/usr/bin/env python3
"""Run the B2 candidate self-check and emit a machine-readable receipt. This is not a protected verdict."""
import json,subprocess,sys
from pathlib import Path
r=subprocess.run([sys.executable,'-B','b2/runner/run_acceptance.py','--self-check','--receipt','b2/CALIBRATION.json'],cwd=str(Path(__file__).resolve().parents[2]),capture_output=True,text=True)
print(r.stdout)
print(r.stderr,file=sys.stderr)
raise SystemExit(r.returncode)
