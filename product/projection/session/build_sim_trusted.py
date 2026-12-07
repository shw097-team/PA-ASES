import shutil, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
repo = ws/"trustroot"/"repo"
trusted = ws/"sim"/"trusted"
if trusted.exists(): shutil.rmtree(trusted)
shutil.copytree(repo, trusted, ignore=shutil.ignore_patterns(".git","__pycache__",".pytest_cache","*.pyc"))
count=0
for p in trusted.rglob("*"):
    if p.is_file():
        try: data=p.read_bytes()
        except OSError: continue
        if b"\r\n" in data:
            p.write_bytes(data.replace(b"\r\n",b"\n")); count+=1
print("normalized", count)
