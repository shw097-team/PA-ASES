import sys, importlib.util, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
spec = importlib.util.spec_from_file_location("pq", r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo\b2\runner\protected_qualify.py")
pq = importlib.util.module_from_spec(spec); spec.loader.exec_module(pq)
print("harness", len(harness.THIN), "product", len(pq.PRODUCT_THIN), "equal", harness.THIN == pq.PRODUCT_THIN)
if harness.THIN != pq.PRODUCT_THIN:
    for i,(a,b) in enumerate(zip(harness.THIN,pq.PRODUCT_THIN)):
        if a!=b: print("first diff", i, a, b); break
