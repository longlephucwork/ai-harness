import tempfile, unittest
from pathlib import Path
from check_gate import check

BUGS = "| ID | Title | Severity | Status | Found in | Rounds |\n|---|---|---|---|---|---|\n| BUG-1 | x | minor | {} | RUN-1 | 0 |\n"
DECS = "| DEC | Q | By | Status | Choice |\n|---|---|---|---|---|\n| DEC-1 | q | a | {} | |\n"


def story(**files):
    d = Path(tempfile.mkdtemp())
    for n, t in files.items():
        (d / n).write_text(t)
    return d


class Gate(unittest.TestCase):
    def test_code_ready(self):
        d = story(**{"implement-plan.md": "x", "coder-log.md": "x"})
        self.assertEqual(check("code-ready", d, "true"), [])
        self.assertEqual(len(check("code-ready", d, "false")), 1)
        self.assertEqual(len(check("code-ready", story(), None)), 2)

    def test_all_passed_bugs(self):
        self.assertEqual(check("all-passed", story(**{"bugs.md": BUGS.format("fixed-verified")})), [])
        self.assertEqual(len(check("all-passed", story(**{"bugs.md": BUGS.format("open")}))), 1)

    def test_delivered(self):
        ok = {"bugs.md": BUGS.format("closed"), "decisions.md": DECS.format("SHIFTED-RIGHT"), "delivery-summary.md": "s"}
        self.assertEqual(check("delivered", story(**ok)), [])
        self.assertEqual(len(check("delivered", story(**{**ok, "decisions.md": DECS.format("OPEN")}))), 1)
        self.assertEqual(len(check("delivered", story(**{**ok, "testing-plan.md": "p"}))), 1)  # no ALL-PASSED line


if __name__ == "__main__":
    unittest.main()
