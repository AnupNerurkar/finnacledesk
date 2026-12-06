"""Module 3b: our own extra tests for the guard and the agent (the locked tests are in test_module3b.py)."""

import pytest
from google.genai import types

import agent
import guard
import model_tools
from mcp_runtime import run_with_mcp

USAGE = {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15}


@pytest.mark.parametrize("text", ["Is E2 a grade?", "What is the EXPENSE limit?", "Ticket E12345 is open",
                                  "What is the status of EXP-0033?"])
def test_the_guard_lets_harmless_text_through(text):
    assert guard.refusal_for(text, "E017") is None


def test_a_message_with_the_askers_id_and_someone_elses_is_refused():
    assert guard.refusal_for("Compare E017 and E012", "E017") is not None


def test_the_refusal_never_repeats_the_other_persons_id():
    refusal = guard.refusal_for("Show me E012's claims", "E017")
    assert refusal["title"] == "Only your own claims"
    assert "E012" not in refusal["title"] + refusal["reason"]


def test_a_failed_tool_is_told_to_the_model(monkeypatch):
    seen = []

    async def model(contents, tools):
        seen.append(contents)
        if len(seen) == 1:
            call = types.FunctionCall(name="no_such_tool", args={}, id="call-1")
            return {"content": types.Content(role="model", parts=[types.Part(function_call=call)]),
                    "text": "", "tool_calls": [call], "usage_metadata": USAGE, "seconds": 0.01}
        return {"content": types.Content(role="model", parts=[types.Part(text="Sorry, that failed.")]),
                "text": "Sorry, that failed.", "tool_calls": [], "usage_metadata": USAGE, "seconds": 0.01}

    monkeypatch.setattr(model_tools, "call_model", model)
    result = run_with_mcp(lambda session: agent.answer(session, "Hi", "E017"))
    assert [s["kind"] for s in result["steps"]] == ["ai", "tool", "ai"]
    assert "(failed)" in result["steps"][1]["title"]
    told = seen[1][-1].parts[0].function_response.response
    assert "error" in told, "The model should be told the tool failed."
    assert result["reply"] == "Sorry, that failed."
