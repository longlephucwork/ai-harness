import subprocess, tempfile, unittest
from pathlib import Path
from remove_part import check

UNWIRE = "git checkout main -- app.py"
CMD = "python3 -c 'import app'"


def repo(app, **extra):
    d = Path(tempfile.mkdtemp())
    git = lambda *a: subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True)
    (d / "app.py").write_text("x = 1\n")
    git("init", "-b", "main"); git("add", "-A"); git("commit", "-m", "base")
    (d / "bulk_export").mkdir()
    (d / "bulk_export" / "__init__.py").write_text("def run(): pass\n")
    (d / "app.py").write_text(app)
    for n, t in extra.items():
        (d / f"{n}.py").write_text(t)
    return d


class RemovePart(unittest.TestCase):
    def test_clean_part_passes_and_repo_is_untouched(self):
        d = repo("import bulk_export\nx = 1\n")
        status = lambda: subprocess.run(["git", "-C", str(d), "status", "--porcelain"], capture_output=True, text=True).stdout
        before = status()
        self.assertEqual(check(d, "bulk_export", UNWIRE, CMD), [])
        self.assertEqual(status(), before)
        self.assertIn("bulk_export", (d / "app.py").read_text())

    def test_hidden_use_fails(self):
        d = repo("import bulk_export\n", other="from bulk_export import run\n")
        self.assertIn("other.py:1", check(d, "bulk_export", UNWIRE, CMD)[0])

    def test_broken_app_fails(self):
        self.assertIn("failed without the part", check(repo("x = 1\n"), "bulk_export", "true", "false")[0])

    def test_failed_unwire_and_bad_folder(self):
        d = repo("x = 1\n")
        self.assertIn("--unwire failed", check(d, "bulk_export", "false", CMD)[0])
        self.assertIn("not a folder", check(d, "nope", UNWIRE, CMD)[0])
        self.assertIn("not a folder", check(d, "..", UNWIRE, CMD)[0])


if __name__ == "__main__":
    unittest.main()
