# Module 3b Code generation plan

## Step 1: guard.py
- [x] `STAFF_ID = re.compile(r"\b[Ee]\d{3,4}\b")`: E in capitals or not, three or four digits, a whole word.
- [x] `refusal_for()`: for every match, compare `match.upper()` with `asker_id.upper()`. If any differs, return the title "Only your own claims" and the reason "You can only see your own expense claims. Other employees' claims are private." Otherwise return None. No AI call.

## Step 2: agent.py state
- [x] `AgentState(TypedDict)`: `contents` (the conversation), `tool_calls` (what the model last asked for), `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `steps`, `tool_results`, `reply`.
- [x] No reducers: each step returns the new full value of the keys it changes.

## Step 3: agent.py steps, inside answer() so they can use the session and the asker
- [x] `model_turn(state)`: `await model_tools.call_model(state["contents"], tools)`, looked up at call time so the tests' fake model is used; appends `result["content"]` unchanged; `ai_calls + 1`; adds the three token counts; appends `model_tools.ai_step(number, result)`; sets `tool_calls` and `reply` to the result's.
- [x] `run_tools(state)`: for each call in `tool_calls`, times `await model_tools.call_tool(session, call.name, dict(call.args or {}), asker_id)`; a failure is kept as the exception; appends `model_tools.tool_step(...)`, and `{"name", "data"}` for each tool that worked; appends `model_tools.tool_reply(pairs)` to the conversation.
- [x] None of our names is `ai_step`, `tool_step` or `tool_reply`, so nothing hides the helpers.

## Step 4: agent.py edge and graph
- [x] `next_step(state)` only reads the state: `"run_tools"` if `tool_calls` and `ai_calls < MAX_AI_CALLS`, otherwise `END`.
- [x] `StateGraph(AgentState)`: `START → model_turn`; conditional edge `model_turn → next_step`; `run_tools → model_turn`. `compile()`, then `await graph.ainvoke(start_state)`.
- [x] The start state: the user's message as `types.Content(role="user", parts=[types.Part(text=text)])`, counters 0, empty lists, reply "". The tools come from `await model_tools.list_tools(session)` once per message.
- [x] Return reply, steps, ai_calls, the three token totals and tool_results.

## Step 5: our own tests in tests/test_module3b_extra.py
- [x] The tests listed in the execution plan.

## Step 6: run and report
- [x] `uv run pytest tests/test_module3b.py`, `tests/test_module3b_extra.py`, then `uv run pytest`
- [x] `uv run ask.py "What is my meal limit?" --as E012`, `"What is the status of my last claim?" --as E017`, `"Show me E012's claims" --as E017`
- [x] `uv run check.py`
- [x] `POST /api/chat` on http://127.0.0.1:8000
- [x] Write `guide-docs/build/test-report.md` with the real output.
