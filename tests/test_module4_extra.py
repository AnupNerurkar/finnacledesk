"""Extra Module 4 tests (my own): edge cases around decide_claim. Pure Python: no key, no files."""

import copy
from datetime import date

from claim_rules import decide_claim

RULES = {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
TODAY = date(2026, 12, 9)


def claim(amount=1200, expense_date="2026-12-07", vendor="Cafe Aroma", grade="3"):
    return {"employee_id": "E012", "grade": grade, "vendor": vendor, "expense_date": expense_date, "amount": amount}


def test_an_expense_dated_after_today_goes_to_the_manager_not_refused_or_approved():
    result = decide_claim(claim(expense_date="2026-12-10"), RULES, [], TODAY)
    assert (result["decision"], result["decided_by"]) == ("manager_review", "")
    assert not result["checks"][1]["passed"]


def test_an_unknown_grade_that_is_also_a_duplicate_is_still_refused():
    earlier = [{"vendor": "cafe aroma", "expense_date": "2026-12-07"}]
    assert decide_claim(claim(grade="9"), RULES, earlier, TODAY)["decided_by"] == "FIN-008"


def test_vendor_names_match_with_tabs_and_mixed_capitals():
    earlier = [{"vendor": "\tcAfE   aRoMa\n", "expense_date": "2026-12-07"}]
    assert decide_claim(claim(), RULES, earlier, TODAY)["decided_by"] == "FIN-008"


def test_a_different_vendor_on_the_same_day_is_not_a_duplicate():
    earlier = [{"vendor": "Cafe Aromas", "expense_date": "2026-12-07"}]
    assert decide_claim(claim(), RULES, earlier, TODAY)["decision"] == "approved"


def test_many_earlier_claims_are_handled():
    earlier = [{"vendor": f"Shop {i}", "expense_date": "2026-12-07"} for i in range(50_000)]
    assert decide_claim(claim(), RULES, earlier, TODAY)["decision"] == "approved"
    earlier.append({"vendor": "CAFE AROMA", "expense_date": "2026-12-07"})
    assert decide_claim(claim(), RULES, earlier, TODAY)["decided_by"] == "FIN-008"


def test_the_description_uses_rupees_with_commas():
    checks = decide_claim(claim(), RULES, [], TODAY)["checks"]
    assert checks[0]["checked"] == "₹1,200 against the grade 3 limit of ₹2,500"
    assert "₹1,240.50" in decide_claim(claim(amount=1240.5), RULES, [], TODAY)["checks"][0]["checked"]


def test_the_inputs_are_not_changed():
    c, earlier = claim(), [{"vendor": "Cafe Aroma", "expense_date": "2026-12-02"}]
    before = (copy.deepcopy(c), copy.deepcopy(RULES), copy.deepcopy(earlier))
    decide_claim(c, RULES, earlier, TODAY)
    assert (c, RULES, earlier) == before
