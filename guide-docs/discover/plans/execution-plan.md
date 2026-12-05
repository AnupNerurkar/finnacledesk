# Module 1 execution plan: the Gemini call

Based on the approved `guide-docs/discover/requirements/requirements.md` (R1 to R7).

## Files, in order

| Order | File | Change |
|---|---|---|
| 1 | `gemini_client.py` | Fill **only the body** of `call_gemini()`. The imports, `MODEL_NAME`, `GeminiAPIError`, the `@traceable` line and the docstring stay exactly as given. |
| 2 | `tests/test_module1_extra.py` (new) | My own tests for the choices in Q2 and Q3. |

No other file changes.

## Units of work

**Unit 1: `call_gemini()` (R1 to R7).**
1. Check the key first (R6). If `GEMINI_API_KEY` is empty, raise `GeminiAPIError` at once, with no retries.
2. Start the timer (R4).
3. Make one attempt in a small inner function that tenacity retries (R5). Each attempt creates the client, sends the question and returns the response (R1). A failed attempt writes one warning line (R7).
4. After 3 failures, tenacity raises its own error, `RetryError`. Turn it into `GeminiAPIError` with a short message, and write one error line (R5, R7).
5. Read the reply and the three counts from the response, and return the dict (R2, R3, R4).

**Unit 2: extra tests.** They use the same kind of fake Gemini as the locked tests, so they need no key:
- **Missing key:** `GeminiAPIError` is raised, and the fake Gemini is never called (R6).
- **No text:** `response.text` is `None`, so `reply` is `""` (R2).
- **Missing count:** a count of `None` becomes `0`, and the other counts are kept as they are (R3).

## How it is checked
- `uv run pytest tests/test_module1.py tests/test_module1_extra.py`: all pass, live test skipped.
- `uv run ask.py "What is FinnacleDesk?" --as E012`: a reply with token counts above zero.
- `uv run check.py`: every line PASS. This includes `POST /api/chat`, the chat page's route.
- `git status --short` shows only `gemini_client.py` changed and the new test file and `guide-docs/` added.

## What I will not do
- Change `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, `tests/test_module1.py`, `pyproject.toml` or `uv.lock`.
- Remove or change the `@traceable` line.
- Estimate or invent token counts.
- Open, print or log `.env` or the key.
- Add packages, conversation history, caching or any other feature beyond `call_gemini()`.
