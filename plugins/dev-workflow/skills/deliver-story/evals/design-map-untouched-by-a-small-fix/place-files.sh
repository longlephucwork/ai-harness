#!/usr/bin/env bash
# Builds the project: shop app + the reviewed FIX-3 story, taken on to DELIVERED.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
base="$here/../small-fix-is-not-made-a-part/files"
cp -R "$here/../files/shop/." .
mkdir -p .tasks && cp -R "$base/tasks/." .tasks/
cp "$here"/files/tasks/FIX-3/*.md .tasks/FIX-3/
cat "$here/files/tasks/FIX-3/handoff-log.add" >> .tasks/FIX-3/handoff-log.md
cat >> .claude/deliver-story.md <<'C'
- docs_index: `docs/project-docs-index.md` · backlog: `docs/backlog.md`
- codebase_docs_dir: `docs/codebase/` · architecture_docs_dir: `docs/architecture/` · testing_docs_dir: `docs/testing/`
C
if [ -d "$here/files/project" ]; then
  cp -R "$here/files/project/." .
  echo '- design_map: `docs/architecture/system-map.md`' >> .claude/deliver-story.md
fi
git init -q -b main && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m base
git checkout -q -b story/FIX-3
cp -R "$here/files/story/." .
git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m "FIX-3 implementation"
