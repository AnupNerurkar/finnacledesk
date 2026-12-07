# Module 4 execution plan

One unit of work: `decide_claim()`.

## Files, in order
1. **Change `claim_rules.py`**: fill in `decide_claim()` and add two small private helpers in the same file (`_rupees()` to write amounts, `_vendor_key()` to compare vendor names). No other file changes.
2. **Add `tests/test_module4_extra.py`** (my own tests, in a new file): a future-dated expense goes to the manager, vendor names with tabs and mixed capitals still match, many earlier claims are handled, an amount with paise is shown with two decimals, and `decide_claim()` doesn't change the lists and dicts it was given.

## Tests that must pass
- `tests/test_module4.py` (locked, 11 tests) and the extra file.
- `uv run pytest`: every earlier module's tests too.
- RC-14 filed through `ask.py` as E012: "Approved automatically (AUTO-001)".
- One receipt filed through `POST /api/chat` on a fresh server at 127.0.0.1:8001.
- `uv run check.py`: every line PASS.

## What I will not do
- Change any given file (`claim_decision.py`, `receipt_flow.py`, `receipt_reader.py`, `claims_store.py`, `handler.py`, `labs/`) or the locked `tests/test_module4.py`.
- Call the AI, read a file, the database or the clock inside `decide_claim()`.
- Build the full build's extras: readable status words for every claim, and claims kept across a conversation.
- Commit, tag or push: the student hasn't asked.
