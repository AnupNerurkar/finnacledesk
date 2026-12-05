# Module 1 code generation plan: the Gemini call

Based on the approved requirements (R1 to R7) and execution plan. I tick each box in the same turn as I finish the step.

## Unit 1: the body of `call_gemini()` in `gemini_client.py`

Nothing above the body changes. The imports, `MODEL_NAME`, `GeminiAPIError`, the given `@traceable(run_type="llm", name="gemini_call", metadata={...})` line and the docstring stay as given.

- [x] **Step 1: check the key (R6).** `api_key = os.getenv("GEMINI_API_KEY")`. If it is empty, log an error and `raise GeminiAPIError("GEMINI_API_KEY is not set")`, before any try. The key's value is never logged.
- [x] **Step 2: start the timer (R4).** `start = time.perf_counter()`, before the first try, so `duration` includes the waits.
- [x] **Step 3: a logging helper for failed tries (R7).** `_log_failed_attempt(retry_state)` writes `logger.warning("Gemini attempt %d of 3 failed: %s: %s", ...)` with the try number and the error's type and message. tenacity calls it through `after=`, which runs after every failed try (checked in tenacity 9.1.4).
- [x] **Step 4: one try, retried by tenacity (R1, R5).** An inner function decorated with
  `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4), after=_log_failed_attempt)`.
  Each try does:
  `client = genai.Client(api_key=api_key)`, then
  `return client.models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`.
  Every error is retried (Q1 A). The waits are about 1 second, then 2 seconds.
- [x] **Step 5: turn tenacity's `RetryError` into `GeminiAPIError` (R5).** `except RetryError as err:`, log one error line with the last error, then `raise GeminiAPIError("Gemini did not answer after 3 attempts") from err`. `RetryError` is imported inside the function body, so the given import lines stay as they are.
- [x] **Step 6: read the answer and the real counts (R2, R3).**
  `reply = response.text or ""`.
  `usage = response.usage_metadata`; each count is `getattr(usage, "<name>", None) or 0`, for `prompt_token_count` → `input_tokens`, `candidates_token_count` → `output_tokens`, `total_token_count` → `total_tokens`. A real count is used exactly as Gemini gives it; only a missing one becomes `0` (Q3 A).
- [x] **Step 7: return (R2 to R4).** `{"reply": reply, "usage_metadata": {...}, "duration": time.perf_counter() - start}`. The `@traceable` line reads the counts from `usage_metadata` for LangSmith's cost.

## Unit 2: `tests/test_module1_extra.py` (new file)

A small fake client, like the one in the locked tests, set in place of `genai.Client` with `monkeypatch`. No key or network is needed.

- [x] **Step 8: missing key (R6).** With `GEMINI_API_KEY` set to `""`, `call_gemini()` raises `GeminiAPIError`, and the fake client is never called.
- [x] **Step 9: no text (R2).** The fake returns `text=None`; `reply` is `""`.
- [x] **Step 10: missing count (R3).** The fake returns `candidates_token_count=None`; `output_tokens` is `0`, and `input_tokens` and `total_tokens` are the real values.

## Run and report

- [x] **Step 11:** `uv run pytest tests/test_module1.py tests/test_module1_extra.py`, `uv run ask.py "What is FinnacleDesk?" --as E012`, `uv run check.py` (it sends "Hello" to `POST /api/chat`), and `git status --short`. Write a short test report quoting the real output.
