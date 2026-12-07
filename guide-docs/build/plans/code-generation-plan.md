# Module 5 code generation plan

All code goes in `links.py`. Imports: `hashlib`, `hmac`, `re`, `sqlite3`.

- [x] **Step 1. `sign()`**: `hmac.new(key, payload.encode("utf-8"), hashlib.sha256).hexdigest()`.
- [x] **Step 2. `make_token()`**: `payload = f"{claim_id}.{decision}.{expires_at}"`; return `f"{payload}.{sign(payload, key)}"`.
- [x] **Step 3. `check_token()` form**: split on "."; exactly 4 parts; claim ID matches `^EXP-\d+$`; decision in `{"approve", "reject"}`; expiry is ASCII digits; signature matches `^[0-9a-f]{64}$`. Anything else: `("invalid", "", "")`.
- [x] **Step 4. `check_token()` signature**: `hmac.compare_digest(sign(first three parts joined by ".", key), signature)`, never `==`. No match: `("invalid", "", "")`.
- [x] **Step 5. `check_token()` expiry**: only after the form and signature pass. `now >= int(expiry)`: `("expired", claim_id, decision)`; otherwise `("ok", claim_id, decision)`.
- [x] **Step 6. `record_decision()`**: one guarded UPDATE, `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`, with parameters; return `cursor.rowcount == 1`. No SELECT first, no `commit()`.
- [x] **Step 7. Run**: `uv run pytest tests/test_module5.py`, `uv run pytest`, `uv run approvals.py list`, `decide` on the Approve link twice, `uv run check.py`. Write `guide-docs/build/test-report.md` quoting the real output.
