"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    amount = float(claim["amount"])
    grade = str(claim.get("grade") or "").strip()
    expense = date.fromisoformat(str(claim["expense_date"]).strip())

    # FIN-001 meal limit. A grade with no limit on the rule card can't be checked, so it fails.
    limit = rules["meal_limit"].get(grade)
    if limit is None:
        within_limit = False
        limit_text = f"{_rupees(amount)}, but no meal limit on the rule card for grade {grade or '(unknown)'}"
    else:
        within_limit = amount <= limit
        limit_text = f"{_rupees(amount)} against the grade {grade} limit of {_rupees(limit)}"

    # FIN-003 deadline, counted in days between two dates (never text). Only "too old" refuses;
    # a date after today is not clearly fine either, so it fails the check and goes to a person.
    max_age = int(rules["max_age_days"])
    age = (today - expense).days
    past_deadline = age > max_age
    in_time = 0 <= age <= max_age
    if age < 0:
        age_text = f"expense dated {expense.isoformat()}, {_days(-age)} after today ({today.isoformat()})"
    else:
        age_text = f"{_days(age)} old (expense {expense.isoformat()}, today {today.isoformat()}) against the limit of {_days(max_age)}"

    # FIN-008 duplicate: the set is built once, then the check is a single lookup.
    seen = {(_vendor_key(e["vendor"]), date.fromisoformat(str(e["expense_date"]).strip())) for e in earlier_claims}
    duplicate = (_vendor_key(claim["vendor"]), expense) in seen
    vendor = " ".join(str(claim["vendor"]).split())
    dup_text = (f"{vendor} on {expense.isoformat()} against {len(earlier_claims)} earlier claims: "
                + ("an earlier claim has the same vendor and date" if duplicate else "no earlier claim with the same vendor and date"))

    checks = [
        {"rule_id": "FIN-001", "name": "Meal within your grade's limit", "checked": limit_text, "passed": within_limit},
        {"rule_id": "FIN-003", "name": f"Claimed within {max_age} days", "checked": age_text, "passed": in_time},
        {"rule_id": "FIN-008", "name": "Not a duplicate", "checked": dup_text, "passed": not duplicate},
    ]

    if duplicate:
        decision, decided_by = "refused", "FIN-008"
    elif past_deadline:
        decision, decided_by = "refused", "FIN-003"
    elif all(c["passed"] for c in checks):
        decision, decided_by = "approved", "AUTO-001"
    else:
        decision, decided_by = "manager_review", ""
    return {"decision": decision, "decided_by": decided_by, "checks": checks}


def _vendor_key(vendor) -> str:
    """A vendor name for comparing: capitals, no spaces at the ends, one space between words."""
    return " ".join(str(vendor or "").split()).upper()


def _days(n: int) -> str:
    return f"{n} day" if n == 1 else f"{n} days"


def _rupees(amount: float) -> str:
    """₹1,200 for a whole amount, ₹1,240.50 when there are paise."""
    return f"₹{amount:,.0f}" if float(amount).is_integer() else f"₹{amount:,.2f}"
