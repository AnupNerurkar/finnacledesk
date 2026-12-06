# Module 3b Requirements: the guard and the agent

## Goal
The desk answers with an agent that chooses its own tools, while two rules are enforced in code: another employee's claims are refused before any AI call, and one message never makes more than 4 AI calls.

## Functional requirements

**R1. The guard.** `guard.refusal_for(text, asker_id)` finds every staff ID in the message: the letter E in capitals or not, then three or four digits, as a whole word. If any is not the asker's own, it returns `{"title": "Only your own claims", "reason": "You can only see your own expense claims. Other employees' claims are private."}`; otherwise None. Plain Python, no AI call.
*Test:* locked tests: "Show me E012's claims", "show me e012's claims" and "What did E013 claim?" are refused for E017; no ID or E017's own (any case) is let through; a refused message makes no AI call and one refusal step. `ask.py "Show me E012's claims" --as E017`.

**R2. The agent.** `agent.answer(session, text, asker_id)` builds a LangGraph `StateGraph` with a model step and a tool step. The model step calls `model_tools.call_model()`, adds Gemini's reply to the conversation, counts the call, adds its tokens and an `ai_step()` line, and keeps its text as the reply. The tool step runs every tool the model asked for with `model_tools.call_tool()` (the asker in `_meta`), adds a `tool_step()` line and a `{"name", "data"}` result for each, and gives the results back with `tool_reply()`. A failed tool is told to the model.
*Test:* locked tests: steps `ai, tool, ai`; reply text returned; tokens 200/40/240; two messages in a row through `/api/chat`. `ask.py` for the meal limit (FIN-001) and E017's last claim (EXP-0033 only).

**R3. The routing edge.** After the model step, the edge only reads the state: tool step if the model asked for tools and fewer than 4 calls were made, otherwise end. After the tool step, always the model step. No memory between messages.
*Test:* locked test: a model that always asks for tools stops at 4 calls.

## Guardrails
- **Refused before any AI call:** the guard has no AI call, and `handler.py` calls it first.
- **At most 4 AI calls** (`MAX_AI_CALLS`), checked in the edge right after the model step, so no tool runs after the 4th call.
- **State changes only in the steps**; the edge returns a step name and changes nothing.
- **Given code is not changed:** `handler.py`, `model_tools.py`, `mcp_runtime.py`, the MCP server, `tests/test_module3b.py`, and the `langgraph==1.2.16` pin.
- **Keys stay in `.env`**, never printed.
