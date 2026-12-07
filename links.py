"""Module 5: signed Approve and Reject links, and "first click wins". Plain Python, no web code.

approvals.py (given) holds the secret key, stores each link's expiry and shows the pages;
it calls these four functions.

A token looks like:  EXP-0035.approve.1795755245.<signature>
  claim ID . decision (approve or reject) . expiry (seconds since 1970, UTC) . signature
The signature is HMAC-SHA256, written as 64 hexadecimal characters, made with the secret key
over the first three parts joined by dots ("EXP-0035.approve.1795755245").
"""

import hashlib
import hmac
import re
import sqlite3

# The form a token's parts must have. [0-9], not \d: \d also matches digits from other scripts.
_CLAIM_ID = re.compile(r"EXP-[0-9]+")
_EXPIRY = re.compile(r"[0-9]+")
_SIGNATURE = re.compile(r"[0-9a-f]{64}")
_DECISIONS = {"approve", "reject"}
_INVALID = ("invalid", "", "")


def sign(payload: str, key: bytes) -> str:
    """The HMAC-SHA256 of payload (as UTF-8) with key, as 64 lower-case hexadecimal characters."""
    return hmac.new(key, payload.encode("utf-8"), hashlib.sha256).hexdigest()


def make_token(claim_id: str, decision: str, expires_at: int, key: bytes) -> str:
    """claim_id.decision.expires_at.signature, where the signature is sign() of the first three parts."""
    payload = f"{claim_id}.{decision}.{expires_at}"
    return f"{payload}.{sign(payload, key)}"


def check_token(token: str, key: bytes, now: int) -> tuple[str, str, str]:
    """Check a token. Return (outcome, claim_id, decision).

    outcome is "invalid" (wrong form: claim IDs look like EXP-0035, the decision is approve or
    reject, the expiry is digits, the signature is 64 hex characters; or a signature that doesn't
    match), "expired" (now is at or after the expiry), or "ok". For "invalid", return "" for
    claim_id and decision. Compare signatures with hmac.compare_digest, never with ==, so the
    time taken doesn't reveal how many characters matched.
    """
    parts = (token or "").split(".")
    if len(parts) != 4:
        return _INVALID
    claim_id, decision, expiry, signature = parts
    if not (_CLAIM_ID.fullmatch(claim_id) and decision in _DECISIONS
            and _EXPIRY.fullmatch(expiry) and _SIGNATURE.fullmatch(signature)):
        return _INVALID
    # The signature covers the first three parts, so changing any of them breaks it.
    # compare_digest takes the same time however many characters match.
    if not hmac.compare_digest(sign(f"{claim_id}.{decision}.{expiry}", key), signature):
        return _INVALID
    # Only a genuine link gets this far: form and signature are checked before the expiry.
    if now >= int(expiry):
        return ("expired", claim_id, decision)
    return ("ok", claim_id, decision)


def record_decision(conn: sqlite3.Connection, claim_id: str, new_status: str) -> bool:
    """Record the manager's decision only if the claim is still waiting. Return True if this click was first.

    Use one guarded UPDATE: set status to new_status and decided_by to 'manager' WHERE the claim_id
    matches AND status is still 'manager_review'. The row count says whether it changed a row:
    1 means this click was first; 0 means someone already decided, and nothing changes.
    Don't commit: approvals.py runs this inside its own transaction.
    """
    # One guarded UPDATE, no read first: the database checks "still waiting" and writes in a single
    # step, so of two clicks arriving together only one can change the row. No commit here.
    cursor = conn.execute(
        "UPDATE claims SET status = ?, decided_by = 'manager' "
        "WHERE claim_id = ? AND status = 'manager_review'",
        (new_status, claim_id),
    )
    return cursor.rowcount == 1
