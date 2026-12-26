import tempfile, unittest
from pathlib import Path
from check_gate import check

BUGS = "| ID | Title | Severity | Status | Found in | Rounds |\n|---|---|---|---|---|---|\n| BUG-1 | x | minor | {} | RUN-1 | 0 |\n"
DECS = "| DEC | Q | By | Status | Choice |\n|---|---|---|---|---|\n| DEC-1 | q | a | {} | |\n"
DESIGN = "## Approach\n\nReuse x.\n\nNo diagram: one-line fix.\n\n"
SCOPE = "| Role | Status |\n|---|---|\n| business-analyst | {} |\n| tester | {} |\n| devops | {} |\n"
REPORT = "# R\n\n## RUN-1 (d)\n\n| Case | Result |\n|---|---|\n| T-1 | FAIL |\n\n## RUN-2 (d)\n\n| Case | Result |\n|---|---|\n| T-1 | {} |\n| X-1 | PASS |\n"
LOG = "# Handoff log\n" + "".join(f"2026-01-01T00:0{i}Z [S-1] {t} x\n" for i, t in enumerate(
    ["CODE-READY", "ALL-PASSED", "ACCEPTED", "DESIGN-OK final", "RELEASE-READY", "DELIVERED", "WRAPPED"]))


def story(**files):
    d = Path(tempfile.mkdtemp()) / "S-1"
    d.mkdir()
    for n, t in files.items():
        (d / n).write_text(t)
    return d


def full(**over):
    f = {"scope.md": SCOPE.format("required", "required", "required"), "bugs.md": BUGS.format("closed"),
         "decisions.md": DECS.format("SHIFTED-RIGHT"), "delivery-summary.md": "- Design map: no change, one-line fix", "test-report.md": REPORT.format("PASS"),
         "testing-plan.md": "p", "handoff-log.md": LOG, "run-log.md": "r"}
    f.update(over)
    return story(**f)


class Gate(unittest.TestCase):
    def test_code_ready(self):
        d = story(**{"implement-plan.md": "x", "coder-log.md": "x", "design.md": DESIGN})
        self.assertEqual(check("code-ready", d, "true"), [])
        self.assertEqual(len(check("code-ready", d, "false")), 1)
        self.assertEqual(len(check("code-ready", d, None)), 1)  # tests must run
        self.assertEqual(len(check("code-ready", story(), None)), 4)

    def test_code_ready_needs_test_plan_when_tester_in_scope(self):
        d = story(**{"implement-plan.md": "x", "coder-log.md": "x", "design.md": DESIGN, "scope.md": SCOPE.format("skipped", "required", "optional")})
        self.assertEqual(check("code-ready", d, "true"), ["testing-plan.md missing"])

    def test_code_ready_needs_design(self):
        def fails(design):
            return len(check("code-ready", story(**{"implement-plan.md": "x", "coder-log.md": "x", "design.md": design}), "true"))
        template = (Path(__file__).resolve().parent.parent / "templates" / "design.md").read_text()
        self.assertEqual(fails(template), 2)  # copied but not filled
        self.assertEqual(fails("## 1. Approach (DEC-1)\nReuse x.\n## Data\n```mermaid\nerDiagram\n```\n"), 0)
        self.assertEqual(fails("## Approach\nReuse x.\n"), 1)
        self.assertEqual(fails("## Approach\nReuse x.\nNo diagram: <why>\n"), 1)
        self.assertEqual(fails("## Approach\n\n## Data\n```mermaid\nerDiagram\n```\n"), 1)

    def test_code_ready_needs_removal_check_per_part(self):
        parts = "| ID | Folder |\n|---|---|\n| P-1 | src/a |\n| P-2 | |\n"  # P-2: unfilled template row
        d = story(**{"implement-plan.md": "x", "coder-log.md": "x", "design.md": DESIGN + parts})
        self.assertEqual(len(check("code-ready", d, "true")), 1)
        (d / "coder-log.md").write_text("- P-1 removal check: PASS (`remove_part.py ...`)")
        self.assertEqual(check("code-ready", d, "true"), [])

    def test_scope_status_with_note(self):
        d = story(**{"implement-plan.md": "x", "coder-log.md": "x", "design.md": DESIGN, "scope.md": SCOPE.format("skipped", "**required** (regression focus)", "optional")})
        self.assertEqual(check("code-ready", d, "true"), ["testing-plan.md missing"])

    def test_all_passed_bugs(self):
        self.assertEqual(check("all-passed", story(**{"bugs.md": BUGS.format("fixed-verified")})), [])
        self.assertEqual(len(check("all-passed", story(**{"bugs.md": BUGS.format("open")}))), 1)

    def test_all_passed_reads_last_run(self):
        self.assertEqual(check("all-passed", full()), [])
        self.assertEqual(len(check("all-passed", full(**{"test-report.md": REPORT.format("BLOCKED")}))), 1)
        self.assertEqual(len(check("all-passed", full(**{"test-report.md": "# R\n"}))), 1)

    def test_delivered(self):
        self.assertEqual(check("delivered", full()), [])
        self.assertEqual(len(check("delivered", full(**{"decisions.md": DECS.format("OPEN")}))), 1)
        no_accept = LOG.replace("ACCEPTED", "QUESTION")
        self.assertEqual(len(check("delivered", full(**{"handoff-log.md": no_accept}))), 1)

    def test_delivered_skipped_roles_not_required(self):
        log = LOG.replace("ACCEPTED", "QUESTION").replace("RELEASE-READY", "QUESTION")
        d = full(**{"scope.md": SCOPE.format("skipped", "required", "optional"), "handoff-log.md": log})
        self.assertEqual(check("delivered", d), [])

    def test_rework_after_review_needs_fresh_checks(self):
        log = LOG + "2026-01-01T01:00Z [S-1] FIXED-RETEST gate 2 change PC-3\n"
        self.assertEqual(len(check("delivered", full(**{"handoff-log.md": log}))), 4)

    def test_commit(self):
        self.assertEqual(check("commit", full()), [])
        self.assertEqual(len(check("commit", full(**{"handoff-log.md": LOG.replace("WRAPPED", "QUESTION")}))), 1)
        template = (Path(__file__).resolve().parent.parent / "templates" / "delivery-summary.md").read_text()
        self.assertEqual(len(check("commit", full(**{"delivery-summary.md": template}))), 1)  # Design map line not filled
        docs = Path(tempfile.mkdtemp())
        (docs / "p.md").write_text("verified: api@pending:S-1")
        self.assertEqual(len(check("commit", full(), docs=docs)), 2)  # stamp left, decision not on the design map
        (docs / "p.md").write_text("| `S-1/DEC-12` |")
        self.assertEqual(len(check("commit", full(), docs=docs)), 1)
        (docs / "p.md").write_text("| `S-1/DEC-1` |")
        self.assertEqual(check("commit", full(), docs=docs), [])
        inside = full()  # the story's own files don't count
        (inside / "design.md").write_text("S-1/DEC-1")
        self.assertEqual(len(check("commit", inside, docs=inside.parent)), 1)


if __name__ == "__main__":
    unittest.main()
