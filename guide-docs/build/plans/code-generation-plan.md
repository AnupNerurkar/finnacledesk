# Module 4 code generation plan

All code goes in `claim_rules.py` (plus a new test file). `decide_claim()` stays pure: its only import is `datetime.date`.

- [x] **Step 1. Helpers.** `_vendor_key(vendor)`: `" ".join(str(vendor).split()).upper()`, so "Cafe  Aroma " and "CAFE AROMA" give the same key. `_rupees(amount)`: "₹1,200" for a whole amount, "₹1,240.50" otherwise.
- [x] **Step 2. FIN-001 meal limit.** Look up `rules["meal_limit"].get(grade.strip())`. If there is no limit, the check fails with "no meal limit on the rule card for grade …". Otherwise it passes when `amount <= limit`, with "₹1,200 against the grade 3 limit of ₹2,500".
- [x] **Step 3. FIN-003 deadline.** `expense = date.fromisoformat(claim["expense_date"])`; `age = (today - expense).days`. Passes when `0 <= age <= rules["max_age_days"]`. `past_deadline = age > max_age_days` (this alone refuses). A future date fails the check but is not "past the deadline", so it goes to the manager. Dates are compared as `datetime.date`, never as text.
- [x] **Step 4. FIN-008 duplicate.** Build `seen = {(_vendor_key(e["vendor"]), date.fromisoformat(e["expense_date"])) for e in earlier_claims}` **once**, then one lookup: `(_vendor_key(claim["vendor"]), expense) in seen`. A set lookup takes about the same time whether there are 5 earlier claims or 50,000; a loop would compare against every one.
- [x] **Step 5. The decision.** In this order: a duplicate is `refused` by FIN-008; past the deadline is `refused` by FIN-003; all three checks passed is `approved` by AUTO-001; anything else is `manager_review` with decided_by `""`.
- [x] **Step 6. Each check** is `{"rule_id", "name", "checked", "passed"}`, in the order FIN-001, FIN-003, FIN-008; `passed` is a real `bool`.
- [x] **Step 7. Extra tests** in `tests/test_module4_extra.py` (as listed in the execution plan).
- [x] **Step 8. Run:** `uv run pytest tests/test_module4.py`, `uv run pytest`, RC-14 through `ask.py` as E012, `POST /api/chat` on 127.0.0.1:8001, `uv run check.py`. Write `guide-docs/build/test-report.md` quoting the real output.
