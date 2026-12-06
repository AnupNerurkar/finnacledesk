# Module 3a: Requirement verification questions

The student asked Claude to take every decision ("take all decisions yourself", 2026-12-06T05:18:40Z). Each answer below is therefore the suggested answer from the student guide (page 03a, Stop 1), filled in by Claude under that instruction. The student can change any answer at review.

## Assumptions
- `data/expense_claims.csv` is small (6 rows) and its columns are: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on.
- `mcp_runtime.call_tool()` puts the asker in `_meta` and reads the tool's result with `json.loads()` on the first text item, so the tool returns one JSON string.
- The given `asker_id_from(ctx)` in `server.py` reads `getattr(ctx.request_context.meta, "asker_id", None)`, exactly as the prompt's rule says.
- The server's logging already goes to standard error (`finnacle_mcp_server/__main__.py`).

## Question 1: What should each claim contain?
A) Every column in `data/expense_claims.csv` (recommended: the tests check every field, and the model may need any of them to answer)
B) Only claim_id, amount and status
C) Every column except employee_id
D) Every column plus the employee's name
E) Other (please describe)

[Answer]: A. Every column in data/expense_claims.csv.

## Question 2: How are dates written?
A) YYYY-MM-DD, as in the file (recommended: one clear format the model can read and compare)
B) DD/MM/YYYY
C) "7 December 2026"
D) A Unix timestamp
E) Other (please describe)

[Answer]: A. YYYY-MM-DD, as in the file.

## Question 3: "Newest first" by which date?
A) The expense date (recommended: "my last claim" is then the first one)
B) The date submitted
C) The claim ID
D) The order in the file
E) Other (please describe)

[Answer]: A. The expense date, so "my last claim" is the first one. (The test does not require the date submitted.)

## Question 4: What about an empty "decided by" for a pending claim?
A) Keep it as an empty value (recommended: the tests check that every field is there)
B) Leave the field out
C) Write "pending"
D) Write null
E) Other (please describe)

[Answer]: A. Keep it as an empty value. The tests check that every field is there.

## Question 5: What does the error say when there is no asker?
A) "No asker_id in request metadata" (recommended: the locked test looks for the word "asker" in the error)
B) "Authentication required: unable to determine who is asking"
C) "Forbidden"
D) Return an empty list instead of an error
E) Other (please describe)

[Answer]: A. "No asker_id in request metadata". The regression test looks for the word "asker" in the error.

## Question 6: Read the file on every call, or keep it in memory?
A) Read it on every call (recommended: the file is small, and the answer is always current)
B) Read it once when the server starts
C) Cache it for a few minutes
D) Load it into a database
E) Other (please describe)

[Answer]: A. Read it on every call. The file is small, and the answer is always current.

## Points every answer above relies on
- The tool takes no inputs at all. It reads who is asking from `_meta`, never from the model, so a cleverly worded message can't make the model name someone else.
- The empty input is checked with a Pydantic model that accepts no fields.
- Amounts stay whole numbers in rupees, as in the file, with no ₹ sign. An employee who has no claims, or isn't in the file, gets an empty list.
