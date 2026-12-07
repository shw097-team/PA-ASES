import hashlib
import json
import sys
import time
from pathlib import Path

proj = Path(sys.argv[1])
product = Path(sys.argv[2])
files = []
for p in sorted(proj.rglob("*")):
    if not p.is_file() or p.name == "MANIFEST.json":
        continue
    files.append({"path": p.relative_to(proj).as_posix(),
                  "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                  "bytes": p.stat().st_size})
record = {"schema_version": 1, "kind": "PUBLIC_PROJECTION_MANIFEST",
          "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
          "files": files}
(proj / "MANIFEST.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(files))
