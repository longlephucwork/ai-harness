#!/usr/bin/env bash
# Builds the project: the Living Core trial 3 app from this repo, as its own git repo on main.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../../../../../../research/living-core/trials/trial-3-living-core/." .
git init -q -b main && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m base
