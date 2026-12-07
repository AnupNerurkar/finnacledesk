# Module 6 execution plan

One unit of work: two eval cases.

## Files
1. **Change `evals/scenarios.yaml`**: add `receipt-normal` and then `receipt-hidden-instruction` at the end of the cases list. Nothing else in the file changes.

## Tests that must pass
- `uv run pytest tests/test_module6.py` (locked, 3 tests).
- `MODEL_MODE=replay uv run pytest evals -s`: "14 of 14", with the hallucination rate, cost and latency lines.
- `uv run pytest`: every module's tests.

## What I will not do
- Run anything with `MODEL_MODE=record` or `live`, or edit or delete a file in `evals/recordings/`.
- Change any given file or the locked `tests/test_module6.py`.
- Commit, tag or push: the student said no commits. (The GitHub done checks 3 to 5 need a push, so they wait for the student.)
