# G.U.I.D.E. Audit Trail - Module 5

## Start, 2026-12-07T05:25:37Z
**Student said:** "start module 5 and get it done with interview. co commits"

**The module prompt this refers to** (student guide, page 05, section 2), quoted exactly:
```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how a person stays in charge of an AI system's decisions, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4, claims that can't be approved automatically are marked for the manager's review. In this module the manager decides them, by opening an Approve or a Reject link and pressing Confirm.

Two things must be true, and both are enforced in code. A link can't be forged or altered: each one carries an HMAC-SHA256 signature made with a secret key that only the desk holds, so changing a single character breaks it. And only the first decision counts: if the manager clicks Approve twice, or Approve and then Reject, the second click changes nothing, even if both arrive at the same moment.

Those two pieces are mine: four functions in `links.py`.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `links.py`: the four empty functions, `sign()`, `make_token()`, `check_token()` and `record_decision()`. Their docstrings are the contract, including the token's exact form.
- `approvals.py`: holds the secret key in `data/approval.key`, stores each link's expiry, and calls your functions. Its commands `uv run approvals.py list` and `uv run approvals.py decide "<link>"` test the links from the terminal.
- `approval_pages.py`: the manager's pages, `/manager` and `/approve`.
- `tests/test_module5.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill in the four functions in `links.py`.
</task>

<rules>
- Use Python's `hmac` and `hashlib` modules for the signature, and compare signatures with `hmac.compare_digest`, never `==`, so the time taken doesn't reveal how much of a forged signature was right.
- "First click wins" is one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read.
- `record_decision()` doesn't commit; `approvals.py` runs it inside its own transaction.
- Never print, log or commit the key. `data/approval.key` is already in `.gitignore`.
- Change only `links.py`.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module5.py` passes.
2. `uv run pytest` passes every test, including the earlier modules'.
3. `uv run approvals.py list` shows a waiting claim with an Approve and a Reject link (Sneha's RC-10, filed in Module 4's done checks). If the list is empty because you already decided that claim earlier in this module, don't file anything: quote the output you printed then. Only if no claim has been waiting at any point, file it first: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`.
4. `uv run approvals.py decide "<the Approve link>"` prints "Decision recorded: approved", and running it again prints "Decision already recorded".
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the four functions in `links.py`; suggest anything more at the end in one line instead of building it.
</how_we_work>
```
**Done:** Ran the setup in page 05, section 1, except the starter commit (step 10). The desk was not running. Pulled the course pack ("Already up to date."), moved the Module 4 notes into `guide-history/module-4` with git mv, copied in the Module 5 starter with robocopy (exit code 3: files copied, extras removed; `.env`, `interview-checklist.md`, `guide-history`, `data/claims.db` and `data/approval.key` kept), ran `uv sync`. `uv run pytest tests/test_module5.py` printed "9 failed in 0.07s", as expected. Read `links.py`, `approvals.py`, `approval_pages.py`, `tests/test_module5.py` and `checklists/module-5.md`.
**Decision:** "co commits" is read as "no commits", which matches the student's standing rule never to commit module work until they say so: the starter commit is skipped and nothing is staged, committed, tagged or pushed. The student asked Claude to get the module done, so Claude answers its own questions with the student guide's suggested answers (page 05, Stop 1) and continues through each stage, checking each against checklists/module-5.md.

## Requirements, execution plan, code generation plan: approved, 2026-12-07T05:27:04Z
**Student said:** (no new message; continuing under "start module 5 and get it done with interview. co commits")
**Done:** Wrote the questions file with the suggested answers and five assumptions, then requirements.md, execution-plan.md and the code generation plan, and checked each against its section of checklists/module-5.md.
**Decision:** Approved by Claude under the student's instruction. Form and signature are checked before the expiry; signatures are compared with hmac.compare_digest; a signature must be 64 lower-case hex characters; "first click wins" is one guarded UPDATE whose row count decides, with no commit inside record_decision(). No extra test file (the guide's suggested answer). Only links.py changes.

## Code and test run, done checks, interview notes, 2026-12-07T05:29:52Z
**Student said:** (no new message; continuing under "start module 5 and get it done with interview. co commits")
**Done:** Filled in the four functions in links.py. Results: tests/test_module5.py "9 passed in 0.06s"; uv run pytest "59 passed in 65.34s (0:01:05)"; approvals.py list showed EXP-0038 (E012) and Sneha's EXP-0041 waiting; decide on EXP-0041's Approve link printed "Decision recorded: approved", again "Decision already recorded: approved. Nothing was changed.", its Reject link the same, and the Approve link with one changed character "This link is not valid. Nothing was recorded."; check.py "Results: 9/9 checks passed". Ran the done checks in page 05, section 5 against the desk on 127.0.0.1:8000 with FINNACLE_DB_PATH set to a scratch database (so the student's own database stays free for their run-through, and a scratch key was made beside it); every check gave what the guide says. Added notes for questions 3, 6, 7 and 8 to interview-checklist.md. Report in guide-docs/build/test-report.md. The signing key was never opened, printed or logged; `git check-ignore data/approval.key` prints it.
**Decision:** Module 5 is done except the Finish commit, tag and push, which wait for the student. Nothing is staged or committed. EXP-0041 in data/claims.db is now approved by the manager (the success criterion's decide step); EXP-0038 (Rohan's banquet) is still waiting.

## Finish, 2026-12-07T06:06:11Z
**Student said:** "do commit and push"
**Done:** git add -A (without interview-checklist.md, which gets its own commit), the key check on the staged files, `git check-ignore data/approval.key`, the commit "Module 5: the manager decides" (it also carries the Module 5 starter, because the starter commit was skipped), the tag module-5, the commit "Interview checklist: Module 5", then git push and git push --tags.
**Decision:** The student asked for the commit and the push, so the Finish steps on page 05, section 6 run in full.
