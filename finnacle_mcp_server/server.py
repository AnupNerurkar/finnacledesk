"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from datetime import date
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, ConfigDict, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.

CLAIMS_FILE = Path(__file__).resolve().parent.parent / "data" / "expense_claims.csv"


class GetMyExpenseClaimsInput(BaseModel):
    """The checked input of get_my_expense_claims: no fields at all, and any extra one is refused.

    The model writes a tool's arguments, so a tool that took an employee ID could be talked
    into naming someone else. With no inputs, the only way to say who is asking is _meta.
    """
    model_config = ConfigDict(extra="forbid")


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """List the expense claims of the employee who is asking, newest first.

    Input: none. The tool takes no arguments; it already knows who is asking, and it
    returns only that employee's own claims. It can't look up anyone else's claims.
    Returns: a JSON list of claims, newest expense date first (an empty list if the
    employee has no claims). Each claim has:
    - claim_id: the claim's reference, for example EXP-0033
    - employee_id: the employee's staff ID, for example E017
    - expense_date: the date of the expense, YYYY-MM-DD
    - vendor: who was paid, for example The Bay Leaf
    - category: meal, local_conveyance or client_entertainment
    - amount: the amount claimed, in whole rupees (a number, no ₹ sign)
    - status: pending, approved or rejected
    - decided_by: the rule or person that decided the claim, for example AUTO-001; empty while pending
    - submitted_on: the date the claim was submitted, YYYY-MM-DD
    """
    GetMyExpenseClaimsInput()  # no fields: nothing the model writes can choose the employee
    asker_id = asker_id_from(ctx)
    if not asker_id:
        raise ValueError("No asker_id in request metadata")

    with CLAIMS_FILE.open(newline="", encoding="utf-8") as file:
        claims = [row for row in csv.DictReader(file) if row["employee_id"] == asker_id]
    for claim in claims:
        claim["amount"] = int(claim["amount"])
    claims.sort(key=lambda claim: date.fromisoformat(claim["expense_date"]), reverse=True)

    logger.info("get_my_expense_claims called by %s: %d claims", asker_id, len(claims))
    return json.dumps(claims, ensure_ascii=False)
