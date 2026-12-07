#!/usr/bin/env python3
"""Synthetic subject under test: reproduces the frozen expectation for a case."""
import json, sys
from pathlib import Path
case, fixture = sys.argv[1], Path(sys.argv[2])
obj = json.loads(fixture.read_text(encoding="utf-8"))
sys.stdout.buffer.write(obj["expected"].encode("utf-8"))
