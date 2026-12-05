# Module 2 Execution plan

## Unit of work 1: the three functions
Files changed, in order:
1. `build_index.py`: the body of `split_into_rules()` only (R1).
2. `handbook_search.py`: the bodies of `search()` (R2) and `found_rule_ids()` (R3) only.

## Tests
- `tests/test_module2.py` (locked, given): run as it is.
- New file `tests/test_module2_extra.py`, our own tests:
  - The last rule (AUTO-001) runs to the end of the handbook.
  - A heading without a valid rule ID is skipped.
  - A reply with no rule IDs, or no passages, gives an empty list.
  - A missing index raises the "run build_index.py" error through `search()`.
  - A distance above 1 still gives a score of 0 or more.

## Unit of work 2: build and check
Run `uv run build_index.py`, the two `ask.py` questions, `uv run check.py`, and `POST /api/chat` on the running desk at http://127.0.0.1:8000. Then write `guide-docs/build/test-report.md` with the real output.

## What we will not do
- Change `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, the download, `clean_markdown()`, the embedding or storing, `open_collection()`, `embed_question()`, `tests/test_module2.py`, or `pyproject.toml`/`uv.lock`.
- Add anything beyond the three functions (ideas go in one line at Finish).
- Commit. The student said not to commit until they say so.
