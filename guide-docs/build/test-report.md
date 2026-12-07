# Module 5 test report

All output below was printed on 2026-12-07 by the commands named. Nothing is from memory.

## Before the code (starter)
`uv run pytest tests/test_module5.py` → `9 failed in 0.07s`

## Locked tests
`uv run pytest tests/test_module5.py` → `9 passed in 0.06s`

## Every test
`uv run pytest` → `59 passed in 65.34s (0:01:05)`

## approvals.py on data/claims.db
`uv run approvals.py list` → `2 claim(s) waiting for the manager:` EXP-0038 Rohan Gupta (E012) and EXP-0041 Sneha Patil (E013), both GRAND MERIDIAN BANQUETS, 2026-12-06, ₹48,000, each with an Approve and a Reject link.

On EXP-0041 (Sneha's RC-10):
```
> decide <Approve link>
Decision recorded: approved
> decide <Approve link>
Decision already recorded: approved. Nothing was changed.
> decide <Reject link>
Decision already recorded: approved. Nothing was changed.
> decide <Approve link with the last character changed>
This link is not valid. Nothing was recorded.
```
The row afterwards: `('EXP-0041', 'approved', 'manager')`.

## check.py
`uv run check.py` → `Results: 9/9 checks passed` (new line: "PASS: data/approval.key is listed in .gitignore").

## The done checks (page 05, section 5)
The desk ran on 127.0.0.1:8000 with `FINNACLE_DB_PATH` set to a fresh scratch database, so the student's own database is untouched for their own run-through. Each step was sent the way the browser sends it.

| # | Did | Printed |
|---|---|---|
| 1 | `uv run pytest` | 59 passed |
| 2 | RC-14 as Ishaan (E015), Yes, file it | "Marked for your manager's review. Claim EXP-0034 … It is now waiting for your manager, who has an Approve link and a Reject link for it." |
| 3 | GET /manager | EXP-0034, Ishaan Malhotra (E015), UDUPI CORNER, 2026-12-08, ₹1,800; failed "Meal within your grade's limit (₹1,800 against the grade 1 limit of ₹1,500)"; Approve and Reject links |
| 4 | Open the Approve link | "Confirm: Approve EXP-0034 … Nothing has been recorded yet. Press Confirm to record this decision." |
| 5 | "What is the status of my last claim?" | "… is currently waiting for your manager's review." (2 AI calls, 1290 tokens, 5.08 s) |
| 6 | Confirm | "Decision recorded: approved" |
| 7 | Ask again | "… is **approved by your manager**." (2 AI calls, 1287 tokens, 4.74 s) |
| 8 | Reopen the Approve link, then the Reject link | "Decision already recorded: approved. Nothing was changed." both times |
| 9 | Approve link with one character changed | HTTP 400, "Link refused … This link is not valid. Nothing was recorded." |
| 10 | `approvals.py list` (scratch database), `check.py` | "No claims are waiting for the manager.", 9/9 PASS |

## Only links.py changed
`git status` shows `links.py` as the only changed file from the starter, apart from the moved `guide-docs` notes. `tests/test_module5.py` is unchanged.
