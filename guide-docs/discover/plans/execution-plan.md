# Module 3b Execution plan

## Unit of work 1: the guard and the agent
Files changed, in order:
1. `guard.py`: the body of `refusal_for()` and one compiled pattern (R1).
2. `agent.py`: the state, the model step, the tool step, the routing edge and the body of `answer()` (R2, R3). `MAX_AI_CALLS = 4` stays as given.

## Tests
- `tests/test_module3b.py` (locked, given) and `tests/test_given_handler.py` (given): run as they are.
- New file `tests/test_module3b_extra.py`, our own tests:
  - The guard lets harmless text through ("E2", "EXPENSE", "E12345", a claim ID such as EXP-0033).
  - A message with the asker's own ID and someone else's is refused.
  - The refusal never repeats the other person's ID.
  - A failed tool is told to the model, and its step says "(failed)".

## Unit of work 2: run and report
Run the tests, the three `ask.py` commands, `uv run check.py`, the whole `uv run pytest`, and the chat page's route on http://127.0.0.1:8000. Then write `guide-docs/build/test-report.md` with the real output.

## What we will not do
- Change `handler.py`, `model_tools.py`, `mcp_runtime.py`, the MCP server, `main.py`, `tests/test_module3b.py`, `pyproject.toml` or `uv.lock`.
- Add conversation memory, questions back to the user, or a YAML allow-list of tools.
- Commit. The student said "no commits".
