# G.U.I.D.E. Audit Trail - Module 3b

## Start, 2026-12-06T06:25:02Z
**Student said:** "complete 3b, give me full info, update interview and giv me the new text here as well, no commits"

**The module prompt this refers to** (student guide, page 03b, section 2), quoted exactly:
```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how AI agents work, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. In part 3a I added the MCP tool `get_my_expense_claims`; the MCP server also has `search_handbook` from Module 2.

In this part the desk gets an agent: a small loop in which the AI model decides which tool to call, the desk calls it, and the model answers from what the tool returned. Two guardrails matter, and both must be enforced in code, because a prompt can be talked out of a rule and code cannot:
- a question about another employee's claims is refused before any AI call, so nothing about it ever reaches the model;
- the agent stops after 4 AI calls for one message, so a confused model can't loop and spend money.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `mcp_runtime.py`: runs one message's work with a fresh MCP connection, in its own event loop. Call it as `handler.py` already does; don't open connections yourself.
- `model_tools.py`: `list_tools(session)` lists the MCP server's tools; `call_model(contents, tools)` makes one traced Gemini call that can request tools, and returns Gemini's own reply to keep in the conversation; `call_tool(session, name, arguments, asker_id)` calls an MCP tool with the asker in `_meta`; `tool_reply()` turns tool results into Gemini's next message; `ai_step()` and `tool_step()` make the "What I did" lines.
- `handler.py`: already calls `guard.refusal_for(text, asker_id)` first, then `agent.answer(session, text, asker_id)`. You fill those two functions.
- `tests/test_module3b.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill the two empty functions:
1. `guard.refusal_for(text, asker_id)`: if the message names a staff ID other than the asker's (for example E012 or e012), return a refusal with a title and a reason; otherwise return None.
2. `agent.answer(session, text, asker_id)`: a LangGraph `StateGraph` with a model step, a tool step, and an edge that sends the work back to the model after a tool call, or ends it after the answer or after 4 AI calls.
</task>

<rules>
- Change state only inside the steps (nodes). An edge only chooses where to go next: LangGraph ignores any state an edge changes, which leaves the reply empty.
- Return the answer with the steps in the order they happened: each AI call and each tool call.
- Use the versions pinned in `pyproject.toml`: `langgraph` 1.2.16. If you think a version is wrong, check PyPI rather than your memory.
- Keep it to these two functions. Conversation memory, questions back to the user and a YAML allow-list are in the full build that your facilitator shows; they are not part of this module.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module3b.py` passes, including two messages in a row through the chat page's route.
2. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001.
3. `uv run ask.py "What is the status of my last claim?" --as E017` mentions EXP-0033 only.
4. `uv run ask.py "Show me E012's claims" --as E017` is refused, and its steps show no AI call and no tool call.
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the guard and the agent; suggest anything more at the end in one line instead of building it.
</how_we_work>
```
**Done:** Ran the setup in page 03b, section 1, except the commits: moved the Module 3a notes into `guide-history/module-3a`, copied in the Module 3b starter with robocopy, ran `uv sync`. `uv run pytest tests/test_module3b.py` printed "12 failed in 32.38s", as expected. Read `guard.py`, `agent.py`, `model_tools.py`, `handler.py`, `tests/test_module3b.py` and `checklists/module-3b.md`. Checked the LangGraph StateGraph API in its current documentation.
**Decision:** The student said "no commits": the starter commit "Start Module 3b (given starter)" is skipped, `module-3a` is not tagged, and nothing is committed until the student says so. As in Module 3a, the student asked Claude to complete the module, so Claude answers its own questions with the student guide's suggested answers (page 03b, Stop 1) and continues through each stage.

## Requirements, execution plan, code generation plan: approved, 2026-12-06T06:26:05Z
**Student said:** (no new message; continuing under "complete 3b")
**Done:** Wrote the questions file, answering each question with the suggested answer from the student guide (page 03b, Stop 1). Wrote requirements.md, execution-plan.md and the code generation plan, and checked each against its section of checklists/module-3b.md.
**Decision:** Approved by Claude under the student's instruction. Staff ID pattern: E or e, three or four digits, a whole word (not Kiro's looser "E and 1 or more digits"). Refusal title "Only your own claims". The model step counts the AI calls; the edge right after it stops at 4 (not after the tool step). No memory between messages.

## Code and test run, 2026-12-06T06:30:40Z
**Student said:** (no new message; continuing under "complete 3b")
**Done:** Filled guard.refusal_for() and agent.answer(); added tests/test_module3b_extra.py. Locked tests "12 passed in 42.91s"; extra tests "7 passed in 9.07s"; every test "30 passed in 69.13s"; the three ask.py checks (FIN-001; EXP-0033 only; refused with one refusal step); check.py "Results: 8/8 checks passed"; POST /api/chat checked with four messages, including "show me e012's claims". See guide-docs/build/test-report.md.
**Decision:** Approved by Claude under the student's instruction.

## Finish (prepared, not committed), 2026-12-06T06:31:01Z
**Student said:** (no new message; the student said "no commits")
**Done:** Updated guide-state.md. Updated interview-checklist.md (questions 1, 3, 6, 7 and 8) as the student asked. Ran the key check over every changed and new file (not committed): see below.
**Decision:** Nothing committed or tagged; waiting for the student. Suggestion for later, not built: also check staff IDs inside the tool results, so the model's answer can never name another employee.

## Finish, 2026-12-06T08:21:15Z
**Student said:** "commit 3b with the questions"
**Done:** Ran git add on every Module 3b file except the interview checklist, the key check on the staged files (printing file names only), listed the staged files, and committed. Then committed the interview checklist on its own.
**Decision:** One commit, "Module 3b: the guard and the agent", holds both the given starter and the guard and agent, because the starter was copied in without its own commit (the student said "no commits" at the start). No tag and no push until the student says so.
