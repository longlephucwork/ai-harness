#!/usr/bin/env bash
# Builds the project: shop app + the reviewed PRICE-1 story (from architect-review-passes-clean-diff), taken on to DELIVERED.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
story="$here/../architect-review-passes-clean-diff/files"
cp -R "$here/../files/shop/." .
mkdir -p .tasks && cp -R "$story/tasks/." .tasks/
cp "$here/files/tasks/PRICE-1/delivery-summary.md" .tasks/PRICE-1/
cat "$here/files/tasks/PRICE-1/handoff-log.add" >> .tasks/PRICE-1/handoff-log.md
cat >> .claude/deliver-story.md <<'C'
- docs_index: `docs/project-docs-index.md` · backlog: `docs/backlog.md`
- codebase_docs_dir: `docs/codebase/` · architecture_docs_dir: `docs/architecture/` · testing_docs_dir: `docs/testing/`
C
if [ -d "$here/files/project" ]; then
  cp -R "$here/files/project/." .
  echo '- design_map: `docs/architecture/system-map.md`' >> .claude/deliver-story.md
fi
git init -q -b main && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m base
git checkout -q -b story/PRICE-1
cp -R "$story/story/." .
git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m "PRICE-1 implementation"
