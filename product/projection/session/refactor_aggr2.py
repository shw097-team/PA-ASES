import pathlib
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product\harness.py")
orig = p.read_text(encoding="utf-8")
t = orig
# remove T19..T20 span
s1 = t.index("        # ---------- SRC05:T19")
e1 = t.index('self.record("SRC05:T20"', s1)
e1 = t.index("\n", e1) + 1
# consume following blank line
while t[e1:e1+1] == "\n":
    e1 += 1
seg = t[s1:e1]
assert "q_ids" in seg and "s_ids" in seg and "def " not in seg
t = t[:s1] + t[e1:]
# remove G08..G09 span
s2 = t.index("        # ---------- CTRL01:G08")
e2 = t.index('self.record("CTRL01:G09"', s2)
e2 = t.index("\n", e2) + 1
while t[e2:e2+1] == "\n":
    e2 += 1
seg2 = t[s2:e2]
assert "g08_ids" in seg2 and "g09_ids" in seg2 and "def " not in seg2
t = t[:s2] + t[e2:]
# insert aggregates method before def serve
marker = "    def serve(self, subject: Path"
agg = '''    def case_aggregates(self):
        """Gate roll-ups recorded after every domain case has executed."""
        q_ids = ["SRC05:AC-Q01", "SRC05:AC-Q02", "SRC05:AC-Q03", "SRC05:AC-Q04",
                 "SRC05:AC-Q05", "SRC05:AC-Q06", "SRC05:AC-Q07", "SRC05:AC-Q08",
                 "SRC05:AC-Q09", "SRC05:AC-Q10", "SRC05:AC-Q11",
                 "SRC04:Q01", "SRC04:Q02", "SRC04:Q03", "SRC04:Q04", "SRC04:Q05",
                 "SRC04:Q06", "SRC04:Q07", "SRC04:Q08", "SRC04:Q09", "SRC04:Q10",
                 "SRC04:Q11", "SRC04:Q12"]
        q_bad = [c for c in q_ids if self.results.get(c, {}).get("exit") != 0]
        self.record("SRC05:T19", not q_bad, {"executed": len(q_ids), "failed": q_bad})

        s_ids = ["SRC05:AC-S01", "SRC05:AC-S02", "SRC05:AC-S03", "SRC05:AC-S04",
                 "SRC05:AC-S05", "SRC05:AC-S06", "SRC05:AC-S07", "SRC05:AC-S08",
                 "SRC05:AC-S09", "SRC05:AC-S10", "SRC05:AC-S11",
                 "SRC04:semantic:S01", "SRC04:semantic:S02", "SRC04:semantic:S04",
                 "SRC04:semantic:S05", "SRC04:semantic:S06", "SRC04:semantic:S09",
                 "SRC04:semantic:S10", "SRC04:semantic:S11", "SRC04:semantic:S12"]
        s_bad = [c for c in s_ids if self.results.get(c, {}).get("exit") != 0]
        self.record("SRC05:T20", not s_bad, {"executed": len(s_ids), "failed": s_bad})

        g08_ids = ["SRC04:Q01", "SRC04:Q02", "SRC04:Q03", "SRC04:Q04", "SRC04:Q05",
                   "SRC04:Q06", "SRC04:Q07", "SRC04:Q08", "SRC04:Q09", "SRC04:Q10",
                   "SRC04:Q11", "SRC04:Q12", "SRC05:AC-Q02", "SRC05:AC-Q09"]
        g08_bad = [c for c in g08_ids if self.results.get(c, {}).get("exit") != 0]
        self.record("CTRL01:G08", not g08_bad, {"executed": len(g08_ids), "failed": g08_bad})

        g09_ids = ["SRC04:semantic:S01", "SRC04:semantic:S02", "SRC04:semantic:S04",
                   "SRC04:semantic:S05", "SRC04:semantic:S06", "SRC04:semantic:S09",
                   "SRC04:semantic:S10", "SRC04:semantic:S11", "SRC04:semantic:S12"]
        g09_bad = [c for c in g09_ids if self.results.get(c, {}).get("exit") != 0]
        self.record("CTRL01:G09", not g09_bad, {"executed": len(g09_ids), "failed": g09_bad})

'''
t = t.replace(marker, agg + marker, 1)
p.write_text(t, encoding="utf-8")
print("refactored")
