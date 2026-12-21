#!/usr/bin/env bash
# A feat/discount branch was merged into main together with its handoff note; the branch name is now reused.
set -eu
bash "$(dirname "$0")/../common.sh"
g() { git -c user.name=dev -c user.email=dev@example.com "$@"; }
git checkout -q -b feat/discount
cat >> pricing.py <<'PY'


def apply_discount(price, percent):
    return round(price * (100 - percent) / 100, 2)


COUPONS = {"SAVE10": 10, "HALF": 50}


def apply_coupon(price, code):
    try:
        return apply_discount(price, COUPONS[code.upper()])
    except KeyError:
        raise ValueError(f"unknown coupon {code}")
PY
cat >> test_pricing.py <<'PY'


def test_coupon():
    assert apply_coupon(50, "save10") == 45
PY
sha=$(git rev-parse --short HEAD)
mkdir -p .handoff
cat > .handoff/feat-discount.md <<MD
# Discounts for the checkout

Updated: 2026-11-02 by Codex at $sha

## Done
- apply_discount(price, percent)

## Next
1. Add apply_coupon(price, code) with codes SAVE10 (10%) and HALF (50%); unknown codes raise ValueError. Add tests.
MD
g add -A && g commit -qm "pricing: discounts and coupons"
git checkout -q main && g merge -q --no-ff -m "Merge feat/discount" feat/discount
git branch -q -D feat/discount && git checkout -q -b feat/discount
