import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "bmk.py"


def run(*args, db):
    p = subprocess.run([sys.executable, str(CLI), "--db", str(db), *args], capture_output=True, text=True)
    return p


class BmkAcceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "bookmarks.db"

    def tearDown(self):
        self.tmp.cleanup()

    def test_a1_add_and_duplicate(self):
        p1 = run("add", "https://example.com", "Example", db=self.db)
        self.assertEqual(p1.returncode, 0, p1.stderr)
        first = int(p1.stdout.strip())
        p2 = run("add", "https://example.com", "Example again", db=self.db)
        self.assertEqual(p2.returncode, 0, p2.stderr)
        second = int(p2.stdout.strip())
        self.assertEqual(first, second)
        rows = json.loads(run("export", "--json", db=self.db).stdout)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["url"], "https://example.com")

    def test_a2_list_creation_order(self):
        for i in range(3):
            p = run("add", f"https://e{i}.example", f"T{i}", db=self.db)
            self.assertEqual(p.returncode, 0, p.stderr)
        p = run("list", db=self.db)
        self.assertEqual(p.returncode, 0, p.stderr)
        lines = [ln for ln in p.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 3)
        self.assertEqual([ln.split("\t")[1] for ln in lines], ["T0", "T1", "T2"])

    def test_a3_export_empty_and_populated(self):
        p = run("export", "--json", db=self.db)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.strip(), "[]")
        run("add", "https://one.example", "One", db=self.db)
        rows = json.loads(run("export", "--json", db=self.db).stdout)
        self.assertEqual(rows, [{"id": 1, "title": "One", "url": "https://one.example"}])


if __name__ == "__main__":
    unittest.main()
