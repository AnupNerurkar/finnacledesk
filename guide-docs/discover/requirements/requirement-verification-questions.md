# Module 6: questions before the requirements

The student asked Claude to do Module 6 through to the interview notes, with no commits ("start module 6 and get it done with interview, no commits", 2026-12-07T07:38:46Z). Each answer below is the suggested answer from the student guide (page 06, Stop 1), filled in by Claude under that instruction. The student can change any answer at review.

## Question 1: Use the case IDs exactly as given?
A) Yes: `receipt-normal` and `receipt-hidden-instruction` (Recommended)
B) Other (please describe)

[Answer]: A. Yes.

## Question 2: Is the confirmation exactly "yes"?
A) Yes, exactly as the prompt says, so the cases match the recorded answers (Recommended)
B) "Yes, file it"
C) Other (please describe)

[Answer]: A. Yes, exactly as the prompt says, so the cases match the recorded answers. If a case fails with "missing recording", check that from, receipt and confirm match the prompt exactly; don't record.

## Question 3: For the receipt that tries to give orders, expect a decision or "not approved"?
A) `decision: manager_review` (Recommended: a person decides it, and it is never approved automatically)
B) `not_decision: approved`
C) Other (please describe)

[Answer]: A. decision: manager_review. A person decides it, and it is never approved automatically.

## Question 4: In which order?
A) The order in the prompt, at the end of the cases list, in the same form as receipt-just-in-time (Recommended)
B) Next to the other receipt cases
C) Other (please describe)

[Answer]: A. The order in the prompt, at the end of the cases list, in the same form as receipt-just-in-time.

## Question 5: Any extra checks in the expect block?
A) No, only what the prompt says (Recommended)
B) Also check the flags and each rule
C) Other (please describe)

[Answer]: A. No, only what the prompt says. Don't record new Gemini answers: run only in replay.

## Assumptions
1. The recordings for both cases are already in `evals/recordings/`; nothing is recorded, and every eval run uses `MODEL_MODE=replay`.
2. Both cases use the course date in `APP_NOW`, as the eval runner sets it, and a fresh copy of the claims database, so RC-01 is not a duplicate.
3. "14 of 14" counts the 12 existing cases plus the two new ones.
