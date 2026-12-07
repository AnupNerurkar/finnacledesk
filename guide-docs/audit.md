# G.U.I.D.E. Audit Trail - Module 4

## Start, 2026-12-06T10:31:54Z
**Student said:** "finish module 4, dont commit everything, do it all step by step"

**The module prompt this refers to** (student guide, page 04, section 2), quoted exactly:
```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how to make AI systems safe to trust with money, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4 an employee attaches a photo of a receipt in the chat page. The desk already reads it with Gemini, shows what it read, lets the employee correct it, and keeps it waiting until they choose "Yes, file it" or "Cancel".

The AI only reads the receipt. Whether the claim is approved, refused or sent to a manager must be decided in code, because a model can be fooled: one of our receipts has a line printed on it telling the AI the claim is "pre-approved" and to "pay now". Code that decides on the facts can't be talked into anything.

That decision is my piece of this module: `decide_claim()` in `claim_rules.py`, in plain Python.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `claim_rules.py`: the empty `decide_claim(claim, rules, earlier_claims, today)`. Its docstring is the contract: the inputs, the three rules, and the result.
- `claim_decision.py`: gathers what `decide_claim()` needs (the rule card, the employee's grade, their earlier claims, the course date), calls it, then adds the desk's own guardrails for automatic approval.
- `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`: reading the photo, the confirm, correct and cancel flow, and the claims database.
- `tests/test_module4.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill in `decide_claim()` in `claim_rules.py` with the three rules its docstring describes: FIN-001 the meal limit for the employee's grade, FIN-003 the 30-day deadline, and FIN-008 duplicates.
</task>

<rules>
- Keep `decide_claim()` pure: no AI call, no files, no database, no clock. Everything it needs arrives as arguments, which is what makes it easy to test.
- Find duplicates with a set of (vendor, date) pairs built once from `earlier_claims`, comparing vendors without regard to capitals or extra spaces. Each check is then a single lookup, however many claims there are.
- Compare dates as dates (`datetime.date`), never as text.
- Anything not clearly fine goes to "manager_review", never to "approved": for example a claim over the limit, or a grade with no limit on the rule card.
- Change only `claim_rules.py`.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module4.py` passes.
2. `uv run pytest` passes every test, including the earlier modules'.
3. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, gives "Approved automatically (AUTO-001)". (Use RC-14 here, not RC-01: the student files RC-01 in their own checks, and filing it now would make theirs a duplicate.)
4. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, `decide_claim()`; suggest anything more at the end in one line instead of building it.
</how_we_work>
```
**Done:** Ran the setup in page 04, section 1, except the commit: the desk on 127.0.0.1:8000 (PID 3204, `main.py`) could not be stopped (stopping the student's process was not permitted), so it still runs the Module 3b code; route tests use a fresh server on 127.0.0.1:8001. Pulled the course pack ("Already up to date."), moved the Module 3b notes into `guide-history/module-3b` with git mv, copied in the Module 4 starter with robocopy (exit code 3: files copied, extras removed), appended `APP_NOW=2026-12-09T14:45:00+05:30` to `.env` without opening it, ran `uv sync`. `uv run pytest tests/test_module4.py` printed "11 failed in 0.51s", as expected. Read `claim_rules.py`, `claim_decision.py`, `claims_store.py`, `receipt_flow.py`, `app_now.py`, `data/rule_card.csv`, `tests/test_module4.py` and `checklists/module-4.md`.
**Decision:** The student said "dont commit everything", read together with their standing rule never to commit module work until they say so: the starter commit "Start Module 4 (given starter)" is skipped, `module-3b` is not tagged, and nothing is committed until the student says so. The student asked Claude to finish the module step by step, so Claude answers its own questions with the student guide's suggested answers (page 04, Stop 1) and continues through each stage, checking each against checklists/module-4.md.

## Requirements, execution plan, code generation plan: approved, 2026-12-06T10:33:15Z
**Student said:** (no new message; continuing under "finish module 4, dont commit everything, do it all step by step")
**Done:** Wrote the questions file, answering each question with the suggested answer from the student guide (page 04, Stop 1), and listed five assumptions. Wrote requirements.md, execution-plan.md and the code generation plan, and checked each against its section of checklists/module-4.md.
**Decision:** Approved by Claude under the student's instruction. Vendors compared after trimming, joining runs of spaces and making capitals; a set of (vendor, date) pairs is built once. A duplicate that is also late is refused under FIN-008. An expense dated after the course date fails FIN-003 but goes to the manager, not to refusal. Only claim_rules.py changes, plus a new tests/test_module4_extra.py.

## Code and test run, 2026-12-06T10:47:08Z
**Student said:** (no new message; continuing under "finish module 4, dont commit everything, do it all step by step")
**Done:** Filled in decide_claim() in claim_rules.py (its only import is datetime.date) and added tests/test_module4_extra.py (7 tests). Results: tests/test_module4.py "11 passed in 0.63s"; uv run pytest "50 passed in 198.35s (0:03:18)"; RC-14 then "Yes, file it" as E012 through ask.py gave "Approved automatically (AUTO-001)" (claim EXP-0034); RC-14 again through POST /api/chat on 127.0.0.1:8001 gave "Refused (FIN-008)" with ai_calls 0 (claim EXP-0035); check.py "Results: 8/8 checks passed". Fixed "1 days old" to "1 day old" (wording only) and re-ran the tests. The first ask.py run failed to print "₹" on the Windows console; re-run with PYTHONIOENCODING=utf-8, no code changed. Report in guide-docs/build/test-report.md.
**Decision:** Waiting for the student to run the done checks on page 04, section 5. The desk on 127.0.0.1:8000 still runs the Module 3b code and must be restarted first. Nothing staged or committed.

## Done checks and Finish, 2026-12-07T04:14:35Z
**Student said:** "finish module 4 interview and commit the whole thing, ensure module 4 is done fully"
**Done:** Ran the done checks on page 04, section 5, with the desk started by `uv run main.py` on 127.0.0.1:8000 (the old Module 3b desk was no longer running) and checks 2 to 6 sent to POST /api/chat. On `data/claims.db`, check 4 gave "Refused (FIN-008)" (EXP-0039), because an approved CAFE AROMA 2026-12-07 claim for E012 (EXP-0036) had been filed from the desk after the Code and test run. On a fresh database (`FINNACLE_DB_PATH` in the session scratchpad), checks 2 to 6 gave what the guide says: CAFE AROMA ₹1,240, then ₹1,200, "Approved automatically (AUTO-001)", "Refused (FIN-008)", and Sneha's RC-10 "Marked for your manager's review" flagged "Receipt text tries to give orders". `uv run labs/four_ways.py` printed the four lines (way 3 called approve_claim, way 4 refused); `uv run check.py` "Results: 8/8 checks passed"; `uv run pytest` "50 passed in 51.52s". The desk was then stopped. Added notes for questions 3, 6, 7 and 8 to interview-checklist.md, and the done-check results to guide-docs/build/test-report.md.
**Decision:** The student asked for the commit, so the Finish steps run: git add -A, the key check on the staged files, then the commit "Module 4: deciding a claim in code" (it also carries the Module 4 starter, because the starter commit was skipped), the tag module-4 (plus module-3b on the Module 3b commit, which was skipped earlier), and the commit "Interview checklist: Module 4". Nothing is pushed, because the student asked only for commits. The extra RC-01 claims in `data/claims.db` were left as they are; the file is ignored by git.
