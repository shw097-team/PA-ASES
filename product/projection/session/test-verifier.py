import importlib.util
import json
import sys
from pathlib import Path

repo = Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
spec = importlib.util.spec_from_file_location("pq", repo / "b2/runner/protected_qualify.py")
pq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pq)

base = Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\harness-local")
res = pq.verify_product_subject(base, "local", "product-thin")
print(json.dumps(res, ensure_ascii=False, indent=2))
sys.exit(0 if res["ok"] else 1)
