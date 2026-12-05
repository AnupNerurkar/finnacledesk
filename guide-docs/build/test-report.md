# Module 1 test report

All output below is quoted from real runs on 2026-12-05.

## 1. Tests: `uv run pytest tests/test_module1.py`
```
......s                                                                  [100%]
6 passed, 1 skipped in 4.63s
```
With the extra tests, `uv run pytest tests/test_module1.py tests/test_module1_extra.py`:
```
......s...                                                               [100%]
9 passed, 1 skipped in 4.75s
```

## 2. Real Gemini: `uv run ask.py "What is FinnacleDesk?" --as E012`
Gemini was busy on the first try, so this run also shows the retry working:
```
gemini_client - WARNING - Gemini attempt 1 of 3 failed: ServerError: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. ...', 'status': 'UNAVAILABLE'}}
httpx2 - INFO - HTTP Request: POST .../gemini-3.5-flash-lite:generateContent "HTTP/1.1 200 OK"
  "reply": "I am FinnacleDesk, the FinWorks employee service desk assistant. I'm here to help you with HR, IT, and internal support questions. How can I assist you today?",
  "usage": {
    "ai_calls": 1,
    "input_tokens": 44,
    "output_tokens": 38,
    "total_tokens": 82,
    "seconds": 5.05
  }
```

## 3. Setup check and chat route: `uv run check.py`
```
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
Results: 7/7 checks passed
```
Note: in the assistant's own shell, the closing line "✓ All checks passed!" crashed with `UnicodeEncodeError: 'charmap' codec can't encode character '✓'`, because that shell writes text as cp1252, which has no ✓. Run again with `PYTHONUTF8=1` (no file changed), it printed "✓ All checks passed! FinnacleDesk is ready to use." and exited with code 0.

## 4. Only the planned files changed: `git diff --stat`
```
 gemini_client.py | 53 ++++++++++++++++++++++++++++++++++++++++++++++++++++-
 1 file changed, 52 insertions(+), 1 deletion(-)
```
The one removed line is `raise NotImplementedError("Module 1: fill in call_gemini()")`. New files: `tests/test_module1_extra.py` and the `guide-docs/` documents.
