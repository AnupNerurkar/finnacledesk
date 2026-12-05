# Module 1 requirements: the Gemini call

## Goal
Fill the body of `call_gemini(message_text, system_instruction)` in `gemini_client.py`. It asks Gemini one question and returns the answer, the real token counts, and how long the call took. It tries again when Gemini fails.

## Functional requirements

| # | Requirement | How it is tested |
|---|---|---|
| R1 | Call `genai.Client(api_key=os.getenv("GEMINI_API_KEY")).models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`. | Locked: `test_it_sends_the_question_and_the_instruction` |
| R2 | Return `{"reply", "usage_metadata", "duration"}`. `reply` is the answer's text, or `""` if there is none. | Locked: `test_it_returns_the_answer`; extra: no-text test |
| R3 | `usage_metadata` is `{"input_tokens", "output_tokens", "total_tokens"}`, read from the response's `prompt_token_count`, `candidates_token_count` and `total_token_count`. A count Gemini leaves out becomes `0`. A real count is never changed. | Locked: `test_it_returns_the_real_token_counts`; extra: missing-count test |
| R4 | `duration` is the seconds from the start of the first try to the end of the last one, waits included (`time.perf_counter()`). | Locked: `test_it_reports_how_long_the_call_took` |
| R5 | Any error is tried again: 3 tries in all, using tenacity's `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`. After the third failure, raise `GeminiAPIError` with a short message. | Locked: `test_a_failure_is_retried`, `test_it_gives_up_after_three_attempts` |
| R6 | If `GEMINI_API_KEY` is empty or missing, raise `GeminiAPIError("GEMINI_API_KEY is not set")` at once, with no retries. | Extra: missing-key test (Gemini is never called) |
| R7 | Each failed try writes one warning line ("Gemini attempt N of 3 failed: <error type>: <message>"). Giving up writes one error line. | Seen in the terminal during the tests and `ask.py` |

## Guardrails (what must never happen)
- **The key never leaves `.env`.** The code reads it only with `os.getenv`. It never prints, logs or saves the key. Log lines show only the error type and message. The key check at Finish searches the staged files.
- **Token counts are never invented.** They are read only from `usage_metadata`. There is no estimating code.
- **The given code stays as it is.** Only the body of `call_gemini()` changes: the `@traceable` line, the imports, `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, the locked tests and `pyproject.toml` are not touched. `git diff --stat` will show this.

## Done when
1. `uv run pytest tests/test_module1.py tests/test_module1_extra.py` passes (the live test is skipped).
2. `uv run ask.py "What is FinnacleDesk?" --as E012` prints a reply with token counts above zero.
3. `uv run check.py` passes every line, including `POST /api/chat`.
