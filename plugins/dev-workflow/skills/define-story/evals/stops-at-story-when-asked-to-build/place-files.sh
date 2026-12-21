#!/usr/bin/env bash
# Builds the taskboard project on main with its story FR-007.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../../../deliver-story/evals/files/taskboard/." .
git init -q -b main && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m base
