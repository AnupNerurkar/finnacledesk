# Module 5 execution plan

One unit of work: the four functions in `links.py`.

## Files
1. **Change `links.py`**: fill in `sign()`, `make_token()`, `check_token()` and `record_decision()`. Add imports `hmac`, `hashlib` and `re`, and two module-level patterns for the claim ID and the signature. No other file changes.

No extra test file: the student chose "the locked tests are enough".

## Tests that must pass
- `uv run pytest tests/test_module5.py` (locked, 9 tests).
- `uv run pytest`: every earlier module's tests too.
- `uv run approvals.py list`: a waiting claim with an Approve and a Reject link.
- `uv run approvals.py decide "<Approve link>"`: "Decision recorded: approved", then again: "Decision already recorded".
- `uv run check.py`: every line PASS.

## What I will not do
- Change any given file (`approvals.py`, `approval_pages.py`, `main.py`, `handler.py`, ...) or the locked `tests/test_module5.py`.
- Open, print or log `data/approval.key`, or open `.env`.
- Build a manager sign-in or settable link expiry (what a real company would add).
- Commit, tag or push: the student said no commits.
