# Module 5: questions before the requirements

The student asked Claude to do Module 5 through to the interview notes, with no commits ("start module 5 and get it done with interview. co commits", 2026-12-07T05:25:37Z; "co commits" read as "no commits", which matches their standing rule). Each answer below is the suggested answer from the student guide (page 05, Stop 1), filled in by Claude under that instruction. The student can change any answer at review.

## Question 1: Is a link valid at the exact moment it expires?
A) No: at or after the expiry it is expired (Recommended: matches the docstring and the locked test `make_token(..., NOW, ...)` is expired at NOW)
B) Yes: valid until one second after the expiry
C) Other (please describe)

[Answer]: A. No: at or after the expiry it is expired.

## Question 2: If a token is both badly formed and expired, which wins?
A) Invalid wins: check the form and the signature before the expiry (Recommended: an unsigned or altered link should say nothing about its expiry)
B) Expired wins
C) Other (please describe)

[Answer]: A. Invalid wins: check the form and the signature before the expiry. Sign the first three parts joined by dots, and compare signatures with hmac.compare_digest, never ==.

## Question 3: Must the claim ID look like EXP- and digits?
A) Yes (Recommended: the docstring says claim IDs look like EXP-0035)
B) No, any text without dots
C) Other (please describe)

[Answer]: A. Yes.

## Question 4: What does an empty token return?
A) ("invalid", "", "") (Recommended: the locked test checks exactly this)
B) Raise an error
C) Other (please describe)

[Answer]: A. Return ('invalid', '', '').

## Question 5: What happens to the transaction when the claim isn't waiting?
A) Nothing changes: record_decision() is one guarded UPDATE whose row count is 0, it returns False, and approvals.py, which owns the transaction, commits or rolls back (Recommended)
B) Read the status first, then write
C) record_decision() commits itself
D) Other (please describe)

[Answer]: A. record_decision() is one UPDATE with WHERE claim_id = ? AND status = 'manager_review', and the row count says whether it changed a row. No separate read first. approvals.py commits; record_decision() doesn't.

## Question 6: Should we add our own extra tests?
A) No, the locked tests are enough (Recommended by the student guide)
B) Yes, in a new file
C) Other (please describe)

[Answer]: A. No, the locked tests are enough. The secret key stays in data/approval.key; it is never printed, logged or committed.

## Question 7: What does check_token() return for an expired link?
[Answer]: For an expired link, return the claim ID and the decision it read. For an invalid link, return '' for both.

## Assumptions
1. The signature is the lower-case hex digest (64 characters), as `sign()`'s docstring and the locked test's expected value say.
2. "Badly formed" means: not exactly four dot-separated parts; a claim ID that is not `EXP-` followed by digits; a decision other than `approve` or `reject`; an expiry that is not all digits; or a signature that is not 64 lower-case hex characters. A signature in capitals is treated as invalid, because `sign()` only makes lower case.
3. `check_token()` uses the `now` it is given (approvals.py passes the real UTC clock), never `APP_NOW`.
4. `record_decision()` sets `decided_by` to `'manager'`, as its docstring says, and uses a parameterised query, never string formatting.
5. The key arrives as a function argument; `links.py` never opens `data/approval.key`.
