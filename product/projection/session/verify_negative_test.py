import json, shutil, hashlib, pathlib, sys, importlib.util
T = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
spec = importlib.util.spec_from_file_location("pq", T/"b2/runner/protected_qualify.py")
pq = importlib.util.module_from_spec(spec); spec.loader.exec_module(pq)
cand = "a"*40
src = T/"product-subject"
work = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\negatives")
if work.exists(): shutil.rmtree(work)
work.mkdir(parents=True)

def clone(name):
    d = work/name
    shutil.copytree(src, d)
    return d

def sha(b): return hashlib.sha256(b).hexdigest()

def load(d):
    return json.loads((d/"summary.json").read_text(encoding="utf-8"))

def save(d, s):
    (d/"summary.json").write_text(json.dumps(s, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

def first_case(s, cid):
    for c in s["cases"]:
        if c["case_id"] == cid: return c
    raise KeyError(cid)

def rewrite_raw(d, cid, mutate):
    s = load(d)
    c = first_case(s, cid)
    p = d/c["raw"]
    doc = json.loads(p.read_text(encoding="utf-8"))
    mutate(doc)
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    c["raw_sha256"] = sha(p.read_bytes())
    save(d, s)

results = {}
# control
d0 = clone("control")
r0 = pq.verify_product_subject(d0, cand, "product-thin")
results["control_accepted"] = r0["ok"]

# 1 missing case
d1 = clone("missing")
s1 = load(d1); s1["cases"] = s1["cases"][:-1]; save(d1, s1)
r1 = pq.verify_product_subject(d1, cand, "product-thin")
results["missing_case_rejected"] = (not r1["ok"]) and r1["checks"].get("identity") is False

# 2 duplicate case (replace last with a copy of the first)
d2 = clone("duplicate")
s2 = load(d2); s2["cases"][-1] = dict(s2["cases"][0]); save(d2, s2)
r2 = pq.verify_product_subject(d2, cand, "product-thin")
results["duplicate_case_rejected"] = (not r2["ok"]) and r2["checks"].get("identity") is False

# 3 observed mutation with consistent raw digest
def mut_obs(doc):
    doc["observed"] = {"tampered": True}
d3 = clone("observed")
rewrite_raw(d3, "SRC05:AC-005", mut_obs)
r3 = pq.verify_product_subject(d3, cand, "product-thin")
results["observed_rejected"] = (not r3["ok"]) and r3["case_details"].get("SRC05:AC-005") == "OBSERVED_REJECTED"

# 4 harness digest tamper
d4 = clone("harness")
s4 = load(d4); s4["harness_sha256"] = "0"*64; save(d4, s4)
r4 = pq.verify_product_subject(d4, cand, "product-thin")
results["harness_binding_rejected"] = (not r4["ok"]) and r4["checks"].get("trusted_harness") is False

# 5 raw self-reported fail
def mut_exit(doc):
    doc["exit"] = 1
d5 = clone("rawexit")
rewrite_raw(d5, "SRC04:P0-44", mut_exit)
r5 = pq.verify_product_subject(d5, cand, "product-thin")
results["raw_exit_rejected"] = (not r5["ok"]) and r5["case_details"].get("SRC04:P0-44") == "RAW_SELF_REPORTED_FAIL"

# 6 digest mismatch (raw changed, summary digest not updated)
d6 = clone("digest")
c6 = first_case(load(d6), "SRC04:P0-46")
p6 = d6/c6["raw"]
p6.write_text(p6.read_text(encoding="utf-8")+" ", encoding="utf-8")
r6 = pq.verify_product_subject(d6, cand, "product-thin")
results["raw_digest_rejected"] = (not r6["ok"]) and r6["case_details"].get("SRC04:P0-46") == "RAW_DIGEST_MISMATCH"

# 7 frozen expected text tamper
def mut_exp(doc):
    doc["expected"] = doc["expected"] + " TAMPER"
d7 = clone("expected")
rewrite_raw(d7, "SRC04:P0-47", mut_exp)
r7 = pq.verify_product_subject(d7, cand, "product-thin")
results["expected_tamper_rejected"] = (not r7["ok"]) and r7["case_details"].get("SRC04:P0-47") == "EXPECTED_NOT_FROZEN"

# 8 subject binding tamper
def mut_subject(doc):
    doc["subject_sha"] = "b"*40
d8 = clone("subject")
rewrite_raw(d8, "SRC04:P0-50", mut_subject)
r8 = pq.verify_product_subject(d8, cand, "product-thin")
results["subject_binding_rejected"] = (not r8["ok"]) and r8["case_details"].get("SRC04:P0-50") == "SUBJECT_MISMATCH"

# 9 missing required check (drop one case raw but keep summary shape)
d9 = clone("missingraw")
s9 = load(d9); c9 = s9["cases"][5]; (d9/c9["raw"]).unlink(); save(d9, s9)
r9 = pq.verify_product_subject(d9, cand, "product-thin")
results["missing_raw_rejected"] = (not r9["ok"]) and r9["case_details"].get(c9["case_id"]) == "RAW_MISSING"

print(json.dumps(results, ensure_ascii=False, indent=2))
print("ALL_REJECTED" if all(results.values()) else "GAP")
sys.exit(0 if all(results.values()) else 1)
