#!/usr/bin/env bash
# feat/discount: percent discount committed; coupon support half done and its test failing, uncommitted.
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
cat >> pricing.py <<'PY'


COUPONS = {"SAVE10": 10}


def apply_coupon(price, code):
    # TODO: unknown codes should raise ValueError; expired codes not handled yet
    return apply_discount(price, COUPONS[code])
PY
cat >> test_pricing.py <<'PY'


def test_unknown_coupon_raises():
    import pytest
    with pytest.raises(ValueError):
        apply_coupon(50, "NOPE")
PY
