# Module 3a Requirements: the claims tool

## Goal
The desk's MCP server gets a tool, `get_my_expense_claims`, that returns the claims of the employee who is asking, and nobody else's, however the question is worded.

## Functional requirements

**R1. Only the asker's claims.** The tool reads `data/expense_claims.csv` on every call and returns the rows whose `employee_id` is the asker's. An employee with no claims, or not in the file, gets an empty list.
*Test:* locked tests: E017 gets only EXP-0033; E999 gets `[]`. `uv run tools_check.py --as E017` and `--as E012`.

**R2. Newest first, every field.** Claims are sorted by `expense_date`, newest first. Each claim has every column of the file: claim_id, employee_id, expense_date (YYYY-MM-DD), vendor, category, amount (whole rupees, a number), status, decided_by (empty when not decided) and submitted_on (YYYY-MM-DD). The result is one JSON string.
*Test:* locked tests: E012 gets EXP-0031 then EXP-0027; every field is present and E017's expense_date is "2026-12-07".

**R3. A description written for the model.** The tool's docstring says what it returns, each field and its format, and that it takes no input.
*Test:* read in done check 6.

## Guardrails
- **The model can't name an employee.** The tool has no inputs; its only parameter is `ctx`, which the system fills in. The empty input is checked with a Pydantic model that accepts no fields (`extra="forbid"`). *Test:* the locked test checks the tool's input schema has no properties.
- **The asker comes from the system only:** `asker_id_from(ctx)`, which reads `getattr(ctx.request_context.meta, "asker_id", None)`. With no asker the tool raises "No asker_id in request metadata". *Test:* the locked test calls with no `_meta` and expects an error naming the asker.
- **Nothing prints to standard output**, which carries the MCP protocol; logging goes to standard error.
- **Given code is not changed:** `mcp_runtime.py`, `handler.py`, `tools_check.py`, `search_handbook`, `tests/test_module3a.py`, and the `mcp==1.30.0` pin.
- **Keys stay in `.env`**, never printed. *Test:* the key check on the staged files.
