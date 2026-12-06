"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re

# A staff ID: the letter E in capitals or not, then three or four digits, as a whole word.
# E012 and e012 match; "E2", "E12345", "EXPENSE" and a claim ID such as EXP-0033 don't.
STAFF_ID = re.compile(r"\b[Ee]\d{3,4}\b")

REFUSAL = {
    "title": "Only your own claims",
    "reason": "You can only see your own expense claims. Other employees' claims are private.",
}


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    own_id = (asker_id or "").upper()
    for staff_id in STAFF_ID.findall(text or ""):
        if staff_id.upper() != own_id:
            return dict(REFUSAL)  # a copy, and it never repeats the other person's ID
    return None
