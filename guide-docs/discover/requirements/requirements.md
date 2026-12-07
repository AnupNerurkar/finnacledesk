# Module 5 requirements: the manager decides

## Goal
Fill in the four functions in `links.py`, so a claim waiting for the manager can be decided only through a link the desk signed, and only once.

## Functional requirements

| # | Requirement | Test |
|---|---|---|
| R1 | `sign(payload, key)` is HMAC-SHA256 of the UTF-8 payload with the key, as 64 lower-case hex characters | `test_the_signature_is_hmac_sha256_in_hex` |
| R2 | `make_token(claim_id, decision, expires_at, key)` is `claim_id.decision.expires_at.signature`, signed over the first three parts joined by dots | `test_a_good_link_works` |
| R3 | `check_token(token, key, now)` returns `("ok", claim_id, decision)` for a good link before its expiry | `test_a_good_link_works` |
| R4 | **A changed link is refused:** any changed character in the claim ID, decision, expiry or signature, or a link signed with another key, gives `("invalid", "", "")` | `test_a_changed_letter_is_refused`, `test_a_link_signed_with_another_key_is_refused` |
| R5 | A badly formed token (empty, too few parts, an unknown decision, nonsense) gives `("invalid", "", "")`; form and signature are checked before the expiry | `test_a_badly_formed_token_is_refused` |
| R6 | **An expired link is refused:** at or after its expiry, `("expired", claim_id, decision)` | `test_an_expired_link_is_refused` |
| R7 | `record_decision(conn, claim_id, new_status)` sets status and `decided_by = 'manager'` only if the claim is still `manager_review`, and returns True only for the first click | `test_the_first_click_records_the_decision` |
| R8 | **A second click changes nothing:** it returns False and leaves the first decision; a claim that was never waiting is never changed | `test_a_second_click_changes_nothing`, `test_a_claim_that_is_not_waiting_is_never_changed` |

## Guardrails (what must never happen, and how code enforces it)
- **No forged or altered link is accepted.** The HMAC-SHA256 signature covers claim ID, decision and expiry, and needs the secret key, which only the desk holds.
- **No timing leak.** Signatures are compared with `hmac.compare_digest`, never `==`.
- **No double decision.** One guarded `UPDATE ... WHERE claim_id = ? AND status = 'manager_review'`; its row count decides. No read-then-write, so two clicks at the same moment can't both win.
- **The caller owns the transaction.** `record_decision()` never commits; `approvals.py` wraps it in `BEGIN IMMEDIATE`.
- **The key stays secret.** It arrives as an argument; it is never printed, logged, read by `links.py` or committed (`data/approval.key` is in `.gitignore`).

## How it is tested
`uv run pytest tests/test_module5.py` (9 locked tests), `uv run pytest` (every module), `uv run approvals.py list` and `decide` twice on the Approve link, and `uv run check.py`.
