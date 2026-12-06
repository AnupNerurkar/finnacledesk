# Module 3a Execution plan

## Unit of work 1: the tool
Files changed, in order:
1. `finnacle_mcp_server/server.py`: below the line "# Module 3a: add the get_my_expense_claims tool below this line.", add a Pydantic model with no fields and the `get_my_expense_claims` tool (R1 to R3). Nothing above that line changes.

## Tests
- `tests/test_module3a.py` (locked, given): run as it is.
- New file `tests/test_module3a_extra.py`, our own tests:
  - A model that passes `employee_id: "E012"` as an argument, while E017 asks, still gets only EXP-0033 (or an error), never E012's claims.
  - A pending claim keeps `decided_by` as an empty value, and amounts are whole numbers.
  - The tool's description names every field and says it takes no input.

## Unit of work 2: run and report
Run both test files, `uv run tools_check.py --as E017`, `--as E012` and `--as E999`, `uv run check.py`, and `POST /api/chat` on http://127.0.0.1:8000 (the route must still work, though it can't use the tool until 3b). Then write `guide-docs/build/test-report.md` with the real output.

## What we will not do
- Change `mcp_runtime.py`, `handler.py`, `tools_check.py`, `main.py`, `search_handbook`, `asker_id_from()`, `tests/test_module3a.py`, `pyproject.toml` or `uv.lock`.
- Wire the tool into the chat page or build an agent (that is Module 3b).
- Add tool inputs such as a date range or an employee ID.
