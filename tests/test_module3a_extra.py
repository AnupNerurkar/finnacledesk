"""Module 3a: our own extra tests for the claims tool (the locked tests are in test_module3a.py)."""

from mcp_runtime import call_tool, run_with_mcp

TOOL = "get_my_expense_claims"


def test_an_employee_id_argument_never_reaches_another_employees_claims():
    """If the model is talked into passing someone's ID, the asker still sees only their own claims."""
    try:
        claims = run_with_mcp(lambda session: call_tool(session, TOOL, {"employee_id": "E012"}, "E017"))
    except RuntimeError:
        return  # refusing the argument outright is also safe
    assert [c["claim_id"] for c in claims] == ["EXP-0033"]
    assert {c["employee_id"] for c in claims} == {"E017"}


def test_a_pending_claim_keeps_an_empty_decided_by_and_amounts_are_whole_rupees():
    claim = run_with_mcp(lambda session: call_tool(session, TOOL, {}, "E017"))[0]
    assert claim["status"] == "pending"
    assert claim["decided_by"] == ""
    assert claim["amount"] == 4200 and isinstance(claim["amount"], int)
    assert claim["submitted_on"] == "2026-12-08"


def test_the_description_names_every_field_and_says_there_is_no_input():
    async def description(session):
        tool = next(t for t in (await session.list_tools()).tools if t.name == TOOL)
        return tool.description
    text = run_with_mcp(description)
    for field in ("claim_id", "employee_id", "expense_date", "vendor", "category",
                  "amount", "status", "decided_by", "submitted_on", "YYYY-MM-DD", "rupees"):
        assert field in text, f"The description doesn't mention {field}."
    assert "no arguments" in text
