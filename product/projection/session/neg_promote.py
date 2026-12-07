import json, pathlib, subprocess, sys, os
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
base = json.loads((repo/"qualification/promotion/MANIFEST.json").read_text(encoding="utf-8"))
cr = repo/"qualification/promotion/CR-TRUST-ROOT.md"
tmp = repo/"qualification/promotion/.tmp-neg"
tmp.mkdir(exist_ok=True)

def run(name, manifest, target="92565ab4630c58ae4ad1da189d30107c192c37da", cr_path=None):
    p = tmp/f"{name}.json"
    p.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    cmd = [sys.executable, str(repo/"b2/promotion/promote.py"), "--repo", "shw097-team/PA-ASES",
           "--target", target, "--candidate", manifest.get("candidate_sha", "6"*40),
           "--cr", str(cr_path or cr), "--manifest", str(p), "--dry-run"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try: out = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: out = {"raw": r.stdout[-200:], "err": r.stderr[-200:]}
    return out.get("code") or out.get("verdict"), r.returncode

m = dict(base); m["observed_sha256"] = "0"*64
print("tamper_observed", run("obs", m))
m = dict(base); m["calibration"] = "FAIL"
print("calibration", run("cal", m))
m = dict(base); m["expected_old"] = "1"*40
print("expected_old", run("old", m))
print("current_target", run("cur", base, target="e15c28432887607878e10ef1fea9e37f8f758422"))
# CR digest mismatch: pass a different file
other = tmp/"other-cr.md"; other.write_text("# other\n", encoding="utf-8")
print("cr_digest", run("crd", base, cr_path=other))
