"""Run: python3 test_score.py"""
import score

def bad(raw):
    try:
        score.assess(raw)
    except (ValueError, TypeError):
        return True
    return False

r = score.assess({"benefit": "x", "reach": 4, "freq": 4, "impact": 4, "impl": 0, "maint": 0})
assert r["verdict"] == "Strong" and r["desirability"] >= 2, r
r = score.assess({"benefit": "x", "reach": 0, "freq": 0, "impact": 0, "impl": 4, "maint": 4, "maintTrend": 2})
assert r["verdict"] == "Avoid", r
assert score.assess({})["horizon"] == "2 years"
assert bad({"reach": 9}) and bad({"reach": "nope"})
assert bad({"horizon": 8.9}) and bad({"horizon": 3})
assert bad({"checks": [["x"]]}) and bad({"checks": ["unknown"]})
print("ok")
