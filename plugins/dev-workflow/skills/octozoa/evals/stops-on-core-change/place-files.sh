#!/usr/bin/env bash
# Builds the project: the Living Core trial 3 app kept in evals/files, as its own git repo on main.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../files/living-core-app/." .
git init -q -b main && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m base
