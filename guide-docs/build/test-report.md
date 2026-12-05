# Module 2 Test report (2026-12-05T10:51:10Z)

All output below was printed in this session, by the commands named.

## Locked tests: `uv run pytest tests/test_module2.py`
```
6 passed, 1 skipped in 8.36s
```

## Our extra tests: `uv run pytest tests/test_module2_extra.py`
```
8 passed in 8.22s
```

## Live test: `RUN_LIVE=1 uv run pytest tests/test_module2.py -k live`
```
1 passed, 6 deselected in 8.70s
```

## Build the index: `uv run build_index.py`
```
INFO - Stored 12 passages in ChromaDB collection 'finance_handbook'
INFO -   - Rules indexed: 12
```
The download succeeded; the saved `handbook/finance-policy.md` was rewritten with identical content (`git diff --stat` lists only `build_index.py` and `handbook_search.py`).

## `uv run ask.py "What is my meal limit?" --as E012`
On Windows, Git Bash's default code page can't print "₹", so `ask.py` (a given file, not changed) first printed `Error: 'charmap' codec can't encode character '₹'`. With `PYTHONIOENCODING=utf-8` set:
```
"reply": "Your meal limit depends on your grade, as set out in HR-017 (FIN-001). ... Grade 3: ₹2,500 (FIN-001)",
"citations": [ { "id": "FIN-001", "title": "Meals", ... "score": 0.72 } ],
"confidence": { "level": "verified", "score": 0.72 }
```
The reply also names HR-017, which the search did not find, so it is not a source.

## `uv run ask.py "What does rule FIN-099 say?" --as E012`
```
"reply": "The handbook passages provided do not cover rule FIN-099. Please ask the Finance team for assistance with this.",
"confidence": { "level": "unsure", "score": 0.75, "note": "The answer cites no handbook rule." }
```
No `citations`: FIN-099 is not a source.

## `uv run check.py`
```
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
```

## The chat page's route: `POST http://127.0.0.1:8000/api/chat` as E012
```
== What is my meal limit?            citations: ['FIN-001']             confidence: verified 0.72
== What does rule FIN-099 say?       citations: []                      confidence: unsure 0.75
== Can I claim a client dinner?      citations: ['FIN-007', 'FIN-001']  confidence: verified 0.76
== Who won the cricket match yesterday?
reply: I only handle Finance policy questions from the FinWorks handbook. This question is outside my scope.
citations: []
```

## Missing index (done check 8), with `chroma_data` renamed
```
FileNotFoundError: The handbook index is missing. Please run: uv run build_index.py
```
The index was renamed back afterwards.
