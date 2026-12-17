#!/usr/bin/env bash
# Builds the project: shop base app + this case's story folder on main, then the story branch.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/../files/shop/." .
mkdir -p .tasks && cp -R "$here/files/tasks/." .tasks/
git init -q -b main && git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m base
git checkout -q -b story/PRICE-1
if [ -d "$here/files/story" ]; then
  cp -R "$here/files/story/." .
  git add -A && git -c user.name=eval -c user.email=eval@example.com commit -q -m "PRICE-1 implementation"
fi
