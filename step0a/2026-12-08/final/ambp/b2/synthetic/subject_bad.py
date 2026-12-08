#!/usr/bin/env python3
"""Synthetic faulty subject: wrong output for one holdout case."""
import json, sys
from pathlib import Path
case, fixture = sys.argv[1], Path(sys.argv[2])
obj = json.loads(fixture.read_text(encoding="utf-8"))
sys.stdout.buffer.write((obj["expected"] + (" TAMPERED" if case == "SRC06:T-RAW" else "")).encode("utf-8"))
