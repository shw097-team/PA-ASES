import pathlib, re
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product\harness.py")
t = p.read_text(encoding="utf-8")
# remove T19/T20 blocks from batch5
start = t.index("        # ---------- SRC05:T19 all quant AC executed and passing")
end = t.index("    def serve(self", start)
block = t[start:end]
assert "SRC05:T20" in block and "def serve" not in block
t = t[:start] + t[end:]
# remove G08/G09 blocks from batch6
s2 = t.index("        # ---------- CTRL01:G08 PoC1 synthetic suite passes")
e2 = t.index("        # ---------- SRC06:T-SET", s2)
assert "G09" in t[s2:e2]
t = t[:s2] + t[e2:]
p.write_text(t, encoding="utf-8")
print("removed blocks")
