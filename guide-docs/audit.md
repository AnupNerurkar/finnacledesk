# G.U.I.D.E. Audit Trail - Module 2

## Start, 2026-12-05T10:43:53Z
**Student said:** "do module 2 step by step"

**The module prompt this refers to** (student guide, page 02, section 2), quoted exactly:
```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how retrieval-augmented generation (RAG) works, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Module 1 works: every message reaches `handle(message, asker)` in `handler.py`, which asks Gemini and shows the reply with its token counts.

In this module the desk answers Finance questions from the company's handbook instead of from Gemini's memory. A finance team must be able to check every answer, so the desk finds the handbook rules closest to the question, gives them to Gemini, and shows as sources only the rules that the search really found. A rule ID that Gemini makes up, such as FIN-099, must never appear as a source.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `build_index.py`: downloads the handbook (falling back to the saved copy in `handbook/`), cleans it, embeds each rule with Gemini (one `types.Content` per text) and stores it in Chroma. Only `split_into_rules()` is yours; it uses the given `RULE_ID_PATTERN`.
- `handbook_search.py`: `open_collection()` opens the index, and `embed_question()` turns a question into a vector. `search()` and `found_rule_ids()` are yours.
- `handler.py`: searches the handbook, gives the passages to Gemini, and uses `found_rule_ids()` to decide which rules to show as sources.
- `tests/test_module2.py`: the tests your work must pass. They use the saved handbook, a fake embedder and a throwaway index, so they need no key. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill three functions, as their docstrings describe:
1. `split_into_rules(text)` in `build_index.py`: one passage per rule, with rule_id, title, text and full_content.
2. `search(question)` in `handbook_search.py`: the TOP_K closest passages, best first, each with a score from 0 to 1.
3. `found_rule_ids(reply, passages)` in `handbook_search.py`: the rule IDs the reply names that the search found, in the order the reply first names them.
</task>

<rules>
- A rule's text runs from the end of its heading to the start of the next heading, so no rule swallows the next one.
- The score is 1 minus the cosine distance that Chroma returns, kept between 0 and 1.
- `found_rule_ids()` is plain Python: no AI call. An ID the search didn't find is never returned.
- Don't change the given helpers, the download or the embedding, and keep `chromadb` at 1.5.9 as pinned. If you think a version is wrong, check PyPI rather than your memory.
- Keys stay in `.env`; never print them.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module2.py` passes (the live test is skipped).
2. `uv run build_index.py` ends with "Rules indexed: 12".
3. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, and its citations list only FIN-001 or other rules the reply names.
4. `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099.
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the three functions; suggest anything more at the end in one line instead of building it.
</how_we_work>
```
**Done:** Ran the setup in page 02, section 1: moved the Module 1 notes into `guide-history/module-1`, copied in the Module 2 starter, committed "Start Module 2 (given starter)" (ed2503c), ran `uv sync`. `uv run pytest tests/test_module2.py` printed "6 failed, 1 skipped in 36.96s", as expected. Read `build_index.py`, `handbook_search.py`, `handler.py`, `tests/test_module2.py`, the handbook and `checklists/module-2.md`.
**Decision:** None yet. Waiting for the student before writing the questions.

## Requirements, execution plan, code generation plan: approved, 2026-12-05T10:45:10Z
**Student said:** "just approve and finish, let me know when fully done, and how i should veryify. make sure every file exists which should. also, make sure to not commit anythinng until i tell u"
**Done:** Wrote the questions file, answering each question with the suggested answer from the student guide (page 02, Stop 1), as the student asked Claude to approve every stage. Wrote requirements.md, execution-plan.md and the code generation plan.
**Decision:** All three approved by the student's message above. A rule's text runs to the next rule heading (the guide's answer); score is 1 minus the cosine distance; found_rule_ids() is plain Python; a missing index is not hidden. No commit until the student says so.

## Code and test run, 2026-12-05T10:51:10Z
**Student said:** (no new message; continuing under the message above)
**Done:** Filled split_into_rules(), search() and found_rule_ids(); added tests/test_module2_extra.py. Locked tests "6 passed, 1 skipped in 8.36s"; extra tests "8 passed in 8.22s"; build_index.py "Rules indexed: 12"; check.py all PASS; POST /api/chat checked with four questions; missing-index error confirmed. See guide-docs/build/test-report.md.
**Decision:** Approved in advance by the student's message above. Note: ask.py needs PYTHONIOENCODING=utf-8 in Git Bash on Windows to print "₹" (given file, not changed).

## Finish (prepared, not committed), 2026-12-05T10:51:38Z
**Student said:** (no new message; the student said not to commit until they say so)
**Done:** Updated guide-state.md. Ran the key check over every changed and new file (not staged): it listed nothing.
**Decision:** Waiting for the student's own done checks and their instruction to commit. Suggestion for later, not built: show each citation's score next to the source in the chat page.

## Finish, 2026-12-05T11:20:58Z
**Student said:** "commit it"
**Done:** Ran git add -A, the key check on the staged files (printing file names only), listed the staged files, and committed.
**Decision:** Commit with the message "Module 2: answers from the handbook", as page 02, section 6 gives it.
