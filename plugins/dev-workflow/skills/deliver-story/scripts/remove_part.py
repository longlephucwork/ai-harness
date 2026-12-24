#!/usr/bin/env python3
"""Prove a feature part can be removed: exit 0 = pass, 1 = fail (reasons on stdout). Your files are not changed.

Usage (from the repo root): remove_part.py <part folder> --unwire "<command>" --cmd "<build/test command>"
In a temporary copy of the repo it deletes the part folder, runs --unwire, checks that no code still names the
folder, then runs --cmd. --unwire may use git (e.g. `git checkout main -- src/server.js`).
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path


def run(cmd, cwd, env=None):
    r = subprocess.run(cmd, shell=True, cwd=cwd, env=env, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)[-2000:]


def check(repo, part, unwire, cmd):
    repo = Path(repo).resolve()
    folder = (repo / part).resolve()
    if not folder.is_dir() or repo not in folder.parents:
        return [f"{part} is not a folder inside {repo}"]
    git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True).stdout
    if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != repo:
        return [f"{repo} is not the repo root"]
    with tempfile.TemporaryDirectory() as tmp:
        # shortcut: copies the whole tree, dependencies included; link them instead if that gets slow
        copy = Path(tmp) / "repo"
        shutil.copytree(repo, copy, symlinks=True, ignore=lambda d, names: [".git"] if Path(d) == repo else [])
        shutil.rmtree(copy / folder.relative_to(repo))
        # own index file, so git in --unwire can't touch the real repo's staging area
        index = Path(tmp) / "index"
        real = Path(git("rev-parse", "--path-format=absolute", "--git-path", "index").strip())
        if real.exists():
            shutil.copy(real, index)
        env = {**os.environ, "GIT_DIR": git("rev-parse", "--absolute-git-dir").strip(),
               "GIT_WORK_TREE": str(copy), "GIT_INDEX_FILE": str(index)}
        code, out = run(unwire, copy, env)
        if code:
            return [f"--unwire failed (exit {code}):\n{out}"]
        name = re.compile(rf"(?<![\w-]){re.escape(folder.name)}(?![\w-])")
        left = []
        for f in git("ls-files", "-co", "--exclude-standard", "-z").split("\0"):
            p = copy / f
            # docs, and dot folders such as .tasks/ or .claude/, may mention the part
            if not f or f.endswith(".md") or f.startswith(".") or p.is_symlink() or not p.is_file():
                continue
            left += [f"{f}:{n}" for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1) if name.search(line)]
        if left:
            return [f"code still names {folder.name}: " + ", ".join(left)]
        code, out = run(cmd, copy)
        return [f"`{cmd}` failed without the part (exit {code}):\n{out}"] if code else []


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("part")
    a.add_argument("--unwire", required=True)
    a.add_argument("--cmd", required=True)
    o = a.parse_args()
    fails = check(".", o.part, o.unwire, o.cmd)
    print("\n".join(f"FAIL removal check: {f}" for f in fails) or f"PASS removal check: {o.part}")
    sys.exit(1 if fails else 0)
