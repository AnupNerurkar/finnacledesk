# Module 4 requirements: deciding a claim in code

## Goal
Fill in `decide_claim(claim, rules, earlier_claims, today)` in `claim_rules.py`, so a confirmed receipt claim is approved, refused or sent to the manager by plain Python, never by the AI model. The model only reads the receipt.

## Functional requirements
Three rules, checked in this order and all three always recorded:

| # | Rule | Passes when | Test |
|---|---|---|---|
| R1 | FIN-001 meal limit | amount is at or under the limit for the employee's grade (grade 1 ₹1,500, 2 ₹2,000, 3 ₹2,500). Exactly at the limit passes; one rupee over fails | `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_…`, `test_the_limit_depends_on_the_grade` |
| R2 | FIN-003 deadline | today (the course date) minus the expense date, as `datetime.date` values, is 0 to 30 days. 30 passes; 31 fails | `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003` |
| R3 | FIN-008 duplicate | no earlier claim has the same vendor and date. Vendors match ignoring capitals and extra spaces; duplicates are found with a set of (vendor, date) pairs built once from `earlier_claims` | `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_…` |

**R4, the decision:**
- a duplicate: `refused`, decided by FIN-008 (even if also late);
- otherwise more than 30 days old: `refused`, decided by FIN-003;
- all three pass: `approved`, decided by AUTO-001;
- anything else: `manager_review`, decided_by `""`.

Tests: `test_a_claim_that_passes_all_three_rules_is_approved`, `test_a_duplicate_wins_over_the_deadline`.

**R5, each check:** `rule_id`, `name`, `checked` (what was compared, in plain words, e.g. "₹1,200 against the grade 3 limit of ₹2,500"), `passed` (True or False). Test: `test_each_check_says_what_was_compared`.

## Guardrails (what must never happen, and how code enforces it)
- **Never approve what can't be checked.** Approval needs all three checks to pass. A claim over the limit, a grade with no limit on the rule card, or an expense dated after today fails a check, so the claim goes to `manager_review`. Test: `test_no_known_limit_for_the_grade_goes_to_the_manager`.
- **The decision is made in code.** `decide_claim()` makes no AI call and reads no file, no database and no clock. Everything arrives as arguments. Checked by reading the code (its only import is `datetime.date`), and by the tests, which run with no key and no files.
- **No wording on a receipt can change the result**, because `decide_claim()` never sees the receipt's printed text.

## How it is tested
`uv run pytest tests/test_module4.py` (11 locked tests), `uv run pytest` (every module), the RC-14 filing through `ask.py`, a filing through `POST /api/chat` on 127.0.0.1:8001, and `uv run check.py`.
