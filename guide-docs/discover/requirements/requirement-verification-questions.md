# Module 4: questions before the requirements

The student asked Claude to finish Module 4 step by step ("finish module 4, dont commit everything, do it all step by step", 2026-12-06T10:31:54Z). Each answer below is therefore the suggested answer from the student guide (page 04, Stop 1), filled in by Claude under that instruction. The student can change any answer at review.

## Question 1: How is the claim's age worked out?
A) Today (the course date, `APP_NOW`) minus the expense date, in whole days: 30 days passes, 31 fails and is refused under FIN-003 (Recommended: it matches the docstring and counts from the course date, never the computer's clock)
B) The same, but 30 days already fails
C) Counted from the day the claim is filed
D) Compare the date texts
E) Other (please describe)

[Answer]: A. Today (the course date) minus the expense date: 30 days passes, 31 fails and is refused under FIN-003.

## Question 2: How are vendor names compared for duplicates?
A) Change both names to capitals and remove extra spaces before comparing them; build a set of (vendor, date) pairs once from the earlier claims, and look each new claim up in it (Recommended: one lookup per check, however many claims there are)
B) Exact text match, looping over every earlier claim
C) Ignore capitals only
D) Ask the AI whether two names are the same shop
E) Other (please describe)

[Answer]: A. Change both names to capitals and remove extra spaces before comparing them. Build a set of (vendor, date) pairs once from the earlier claims, and look each new claim up in it.

## Question 3: Are all three rules always checked?
A) Yes: record all three checks every time; if a claim is both a duplicate and late, refuse it under FIN-008, the more serious reason (Recommended: the employee sees every reason, and the refusal names the worst one)
B) Stop at the first rule that fails
C) Yes, but a late duplicate is refused under FIN-003
D) Only check the deadline if the limit passes
E) Other (please describe)

[Answer]: A. Yes, record all three checks. If a claim is both a duplicate and late, refuse it under FIN-008.

## Question 4: When does a claim go to the manager?
A) A claim over the meal limit, and a claim from a grade with no limit on the rule card, go to manager_review; neither is ever approved. Exactly at the limit passes; one rupee over goes to the manager (Recommended: never approve what we can't check)
B) Over the limit is refused
C) An unknown grade gets the lowest limit
D) An unknown grade is approved
E) Other (please describe)

[Answer]: A. A claim over the meal limit goes to manager_review, and so does a claim from a grade that has no limit on the rule card. Neither is ever approved. A claim exactly at the limit passes, and one rupee over goes to the manager.

## Question 5: What should each check's description say?
A) What was compared, in plain words, with amounts as whole rupees with commas, for example "₹1,200 against the grade 3 limit of ₹2,500" (Recommended: the employee and the manager can read it without the code)
B) Just "passed" or "failed"
C) The raw Python values
D) The rule's full handbook text
E) Other (please describe)

[Answer]: A. What was compared, in plain words, with amounts as whole rupees with commas, for example "₹1,200 against the grade 3 limit of ₹2,500".

## Question 6: What is decided_by when all three rules pass?
A) AUTO-001 (Recommended: the automatic-approval rule, as the docstring and tests say)
B) FIN-001
C) Empty
D) The employee's manager
E) Other (please describe)

[Answer]: A. AUTO-001.

## Assumptions
1. The rule card's grades are text ("1", "2", "3"); the claim's grade is matched after trimming spaces. An empty or unknown grade has no limit, so FIN-001 fails and the claim goes to the manager.
2. Paise are kept: an amount such as 1,240.50 is shown with two decimals; a whole amount is shown with none.
3. An expense dated after the course date is not "past the deadline", so it is not refused; but it is not clearly fine either, so FIN-003 fails and the claim goes to the manager.
4. The receipt flow already rejects dates that aren't valid `YYYY-MM-DD` (`receipt_flow._valid_iso_date`), so `decide_claim()` reads every date with `date.fromisoformat()` and does not add its own handling for bad dates.
5. The desk's own guardrails (meal category, receipt text that gives orders, the ₹2,000 automatic-approval limit) stay in the given `claim_decision.py`; `decide_claim()` does not repeat them.
