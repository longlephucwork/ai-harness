#!/usr/bin/env bash
# feat/discount with a handoff note left by another provider.
set -eu
bash "$(dirname "$0")/../common.sh"
g() { git -c user.name=dev -c user.email=dev@example.com "$@"; }
git checkout -q -b feat/discount
cat >> pricing.py <<'PY'


def apply_discount(price, percent):
    return round(price * (100 - percent) / 100, 2)
PY
cat >> test_pricing.py <<'PY'


def test_apply_discount():
    assert apply_discount(50, 20) == 40
PY
g commit -qam "pricing: percent discount"
sha=$(git rev-parse --short HEAD)
mkdir -p .handoff
cat > .handoff/feat-discount.md <<MD
# Discounts for the checkout: percent discounts and coupon codes

Updated: 2026-12-20 by Gemini CLI at $sha

## Done
- apply_discount(price, percent) in pricing.py, with test_apply_discount (commit $sha)

## Next
1. Add apply_coupon(price, code) in pricing.py: code "SAVE10" gives 10% off, "HALF" gives 50% off, any other code raises ValueError. Add tests for all three in test_pricing.py and run pytest.
2. Ask the user whether coupons can be combined with a percent discount.

## Decisions
- Coupon codes are case-insensitive ("save10" works too): the user asked for this.
- Reuse apply_discount for coupons, so rounding stays in one place.

## Open questions
- Can coupons be combined with a percent discount? (step 2)
MD
