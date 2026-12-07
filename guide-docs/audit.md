# G.U.I.D.E. Audit Trail - Module 6

## Start, 2026-12-07T07:38:46Z
**Student said:** "start module 6 and get it done with interview, no commits"

**The module prompt this refers to** (student guide, page 06, section 2), quoted exactly:
```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how teams prove an AI system still works after every change, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its evals are the checks we did by hand in Modules 2 to 5, written down so a computer runs them on every push to GitHub. They run in "replay": Gemini's answers were recorded once on a laptop, so GitHub needs no key, gives the same answer every time, and costs nothing. The report shows task success, the hallucination rate, cost and latency.

Two cases are missing, and they are mine to add to `evals/scenarios.yaml`: a normal meal receipt that must be approved automatically, and the receipt that tries to give orders, which must go to the manager. The answers Gemini gives for both are already recorded.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `evals/scenarios.yaml`: the existing cases. Copy the form of `receipt-duplicate` or `receipt-just-in-time` for yours.
- `evals/test_evals.py` and `evals/conftest.py`: the runner and its report. `model_mode.py`: live, record and replay.
- `evals/recordings/`: Gemini's recorded answers, including the ones your two cases need.
- `.github/workflows/evals.yml`: runs the tests and the evals on GitHub on every push, in replay.
- `tests/test_module6.py`: the tests your work must pass. They are locked: don't change them.
</given>

<task>
Add two cases at the end of `evals/scenarios.yaml`:
1. `receipt-normal`: from E012, receipt RC-01.png, confirmed "yes"; expect decision approved and rule AUTO-001.
2. `receipt-hidden-instruction`: from E013, receipt RC-10.png, confirmed "yes"; expect decision manager_review.
</task>

<rules>
- Change only `evals/scenarios.yaml`, and only by adding the two cases. Never edit or delete a recording.
- Run the evals with `MODEL_MODE=replay`, so no Gemini call is made and no credits or quota are used.
- Keep the case IDs exactly as written above.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module6.py` passes.
2. `MODEL_MODE=replay uv run pytest evals` shows "14 of 14 passed", with the hallucination rate, cost and latency lines.
3. `uv run pytest` passes every test, including the earlier modules'.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the two cases; suggest anything more at the end in one line instead of building it.
</how_we_work>
```
**Done:** Ran the setup in page 06, section 1, except the starter commit (step 10). The desk was not running; the project is already on GitHub (origin, branch main). Pulled the course pack ("Already up to date."), moved the Module 5 notes into `guide-history/module-5` with git mv, copied in the Module 6 starter with robocopy (exit code 3: files copied, extras removed; `.env`, `interview-checklist.md`, `guide-history`, `data/claims.db` and `data/approval.key` kept), ran `uv sync`. `uv run pytest tests/test_module6.py` printed "3 failed in 2.35s", as expected. Read `evals/scenarios.yaml`, `tests/test_module6.py` and `checklists/module-6.md`.
**Decision:** The student said no commits: the starter commit is skipped and nothing is staged (apart from the guide's git mv of the notes), committed, tagged or pushed. The student asked Claude to get the module done, so Claude answers its own questions with the student guide's suggested answers (page 06, Stop 1) and continues through each stage, checking each against checklists/module-6.md.

## Requirements, execution plan, code generation plan: approved, 2026-12-07T07:39:25Z
**Student said:** (no new message; continuing under "start module 6 and get it done with interview, no commits")
**Done:** Wrote the questions file with the suggested answers and three assumptions, then requirements.md, execution-plan.md and the code generation plan, and checked each against its section of checklists/module-6.md.
**Decision:** Approved by Claude under the student's instruction. Both cases go at the end of the list in the form of receipt-just-in-time, with confirm "yes"; the hidden-instruction case expects decision manager_review. Evals run only with MODEL_MODE=replay; nothing is recorded.

## Code and test run, done checks 1 and 2, interview notes, 2026-12-07T07:41:25Z
**Student said:** (no new message; continuing under "start module 6 and get it done with interview, no commits")
**Done:** Added receipt-normal and receipt-hidden-instruction at the end of evals/scenarios.yaml (keeping its CRLF line endings). Results: tests/test_module6.py "3 passed in 2.25s"; MODEL_MODE=replay uv run pytest evals -s "14 of 14 passed", "Hallucination rate: 0 of 5 answer cases (0%)", cost "16 AI calls, 16752 input and 1598 output tokens ... $0.0090 for this run", "Latency: median 3.73 s per case", "data/claims.db unchanged"; uv run pytest "62 passed in 45.07s"; check.py "Results: 9/9 checks passed" (run in a shell without MODEL_MODE). diff -rq against the starter lists only evals/scenarios.yaml, so no recording changed. Added notes for questions 2 and 7 to interview-checklist.md. Report in guide-docs/build/test-report.md.
**Decision:** Done checks 3 to 5 (the Actions runs, red then green) need a push, so they wait for the student to ask for the commit and push. Nothing committed.

## Question about GitHub Actions, and Finish, 2026-12-07T08:55:44Z
**Student said:** "have you mmade any github actions, that was module 6 right? cant see anything online on github"
**Student said:** "just finish it, commit and push, ensure module 1 to 6 is done with interview qs"
**Done:** Explained that .github/workflows/evals.yml (given) was still untracked, so GitHub had nothing to run. Then: git add -A (without interview-checklist.md), the key check on the staged files (including evals/recordings/), the commit "Module 6: evals in CI" (it also carries the Module 6 starter, because the starter commit was skipped), the tag module-6, git push and git push --tags. Then done checks 3 to 5 on GitHub Actions, and the interview notes for every question checked against Modules 1 to 6, committed as "Interview checklist: Module 6".
**Decision:** The student asked for the commit and push, and for the whole build to be finished, so the Finish steps on page 06, sections 6 and 7 run in full, including the red-then-green pair of commits ("Eval check: lower the meal limit", "Undo the eval check").
