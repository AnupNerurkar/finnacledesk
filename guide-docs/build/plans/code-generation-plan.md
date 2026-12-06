# Module 3a Code generation plan

## Step 1: the empty input model in server.py
- [x] `class GetMyExpenseClaimsInput(BaseModel)` with `model_config = ConfigDict(extra="forbid")` and no fields, so any argument at all is rejected.

## Step 2: the tool in server.py
- [x] `@mcp.tool()` on `def get_my_expense_claims(ctx: Context) -> str`. Its only parameter is `ctx`, which FastMCP fills in and leaves out of the input schema, so the model sees a tool with no inputs.
- [x] `GetMyExpenseClaimsInput()` checks the (empty) input, as `search_handbook` checks its own.
- [x] Read the asker with the given `asker_id_from(ctx)` (`getattr(ctx.request_context.meta, "asker_id", None)`; the meta is an object). If there is none, raise `ValueError("No asker_id in request metadata")`.
- [x] Read `data/expense_claims.csv` (path from this file's folder, not the working folder) with `csv.DictReader`, on every call.
- [x] Keep the rows whose `employee_id` equals the asker's. Turn `amount` into an `int`; keep every other value as its text, so dates stay YYYY-MM-DD and an empty `decided_by` stays "".
- [x] Sort by `expense_date`, newest first (YYYY-MM-DD text sorts in date order; parsed with `date.fromisoformat` to be safe).
- [x] Log the asker and the count with `logger.info` (standard error). No `print`.
- [x] Return `json.dumps(claims, ensure_ascii=False)`: one JSON string, as `call_tool()` expects.
- [x] The docstring, written for the model: what it returns, each field with its format (dates YYYY-MM-DD, amount in whole rupees), newest first, and that it takes no input.

## Step 3: our own tests in tests/test_module3a_extra.py
- [x] The tests listed in the execution plan.

## Step 4: run and report
- [x] `uv run pytest tests/test_module3a.py` and `uv run pytest tests/test_module3a_extra.py`
- [x] `uv run tools_check.py --as E017`, `--as E012`, `--as E999`
- [x] `uv run check.py`
- [x] `POST /api/chat` on http://127.0.0.1:8000
- [x] Write `guide-docs/build/test-report.md` with the real output.
