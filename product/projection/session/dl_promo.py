import json, urllib.request, urllib.error, zipfile, pathlib, hashlib
tok = open(r"C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt", encoding="utf-8").read().strip()
repo = "shw097-team/PA-ASES"; run_id = 47858687780
H = {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
def get(url, headers):
    req = urllib.request.Request(url, headers=headers)
    class NoRedir(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k): return None
    op = urllib.request.build_opener(NoRedir)
    try:
        with op.open(req, timeout=60) as r: return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e: return e.code, dict(e.headers), e.read()
st, hd, body = get(f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/artifacts", H)
arts = json.loads(body)["artifacts"]
print("artifacts", [a["name"] for a in arts])
for name in ("candidate-result",):
    art = next(a for a in arts if a["name"] == name)
    st, hd, _ = get(f"https://api.github.com/repos/{repo}/actions/artifacts/{art['id']}/zip", H)
    print(name, "first", st, hd.get("Location", "")[:60])
    if st in (301,302,303,307,308) and hd.get("Location"):
        req = urllib.request.Request(hd["Location"])
        with urllib.request.urlopen(req, timeout=120) as r: data = r.read()
        dest = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\promotion-195")
        dest.mkdir(parents=True, exist_ok=True)
        zp = dest/(name+".zip"); zp.write_bytes(data)
        with zipfile.ZipFile(zp) as zf: zf.extractall(dest)
        print("downloaded", len(data))
