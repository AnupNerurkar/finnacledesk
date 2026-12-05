# Module 1: Requirement verification questions

Answer each question by writing a letter (or your own words) on its `[Answer]:` line. Each question changes what I build. My recommendation is marked, with the reason.

## Assumptions I am making

Tell me if any of these is wrong:

1. **Only the body of `call_gemini()` changes.** The imports, `MODEL_NAME`, `GeminiAPIError` and the `@traceable` line stay exactly as given.
2. **The library versions stay as locked**: google-genai 3.6.1, tenacity 9.1.4, langsmith 0.15.1 (from `uv.lock`). `pyproject.toml` is not changed.
3. **"Try at most 3 times" means 3 attempts in all** (the first try plus 2 retries), with waits of about 1 second, then 2 seconds, between them. The locked test `test_it_gives_up_after_three_attempts` checks exactly this.
4. **The retry wraps only the Gemini call**, not the whole of `handle()`. `handler.py` already turns a `GeminiAPIError` into a friendly reply, so I don't touch it.
5. **`duration` is measured with `time.perf_counter()`** from before the first attempt to after the last one, so it includes the waits. The docstring asks for this.
6. **No new packages and no new files** apart from the documents in `guide-docs/`, and an extra test file only if you choose one in question 5.

## Questions

### Q1. Which errors should be retried?
Gemini can fail because it is busy (error 429 "too many requests", or 503 "overloaded"). It can also fail for reasons that will never fix themselves, such as a wrong key (401/403) or a bad request (400).

- A. Retry every error, 3 attempts in all. Simple, and it is what the locked tests check (they use a plain `RuntimeError`).
- B. Retry only "busy" errors (429 and 5xx); fail at once on the others.
- C. Retry every error except a wrong key or a bad request (400, 401, 403), which fail at once.
- D. Retry only network errors (timeouts, lost connection).
- Other (please describe)

**Recommended: A.** The locked test needs a plain `RuntimeError` to be retried, and B or D would fail it. A costs at most 3 seconds of waiting before a friendly reply.

[Answer]: A

### Q2. What should happen when `GEMINI_API_KEY` is missing from `.env`?
`genai.Client(api_key=None)` fails at once with "No API key was provided" (I tried it without a key).

- A. Raise `GeminiAPIError("GEMINI_API_KEY is not set")` at once, without retrying. The student sees the real cause in the log.
- B. Treat it like any other failure: try 3 times, then raise `GeminiAPIError`.
- C. Let the `ValueError` go up unchanged. `handler.py` would show "unexpected issue" instead of the friendly connection reply.
- D. Stop the program at import time if the key is missing.
- Other (please describe)

**Recommended: A.** Retrying a missing key can never work, and a clear message saves you time when setting up.

[Answer]: A

### Q3. What should the reply and token counts be when Gemini returns no text, or leaves out a count?
This can happen when Gemini blocks an answer for safety: `response.text` is `None`, and some counts can be `None`.

- A. Reply `""` (as the docstring says). A missing count becomes `0`, because Gemini charged nothing for it. A real count is never changed.
- B. Reply `""`, and leave a missing count as `None`.
- C. Treat it as a failure and retry.
- D. Reply `""`, and raise `GeminiAPIError` if any count is missing.
- Other (please describe)

**Recommended: A.** `handler.py` adds and shows the counts, so `None` would break the chat page, and `0` is a true count, not an estimate.

[Answer]: A

### Q4. What should the log say when an attempt fails?
`gemini_client.py` already has a `logger`. The key is never logged in any option.

- A. One warning line per failed attempt ("Gemini attempt 1 of 3 failed: <error type>: <message>"), and an error line when all 3 fail.
- B. Only an error line when all 3 fail.
- C. Nothing; `handler.py` already logs the final error.
- D. Full tracebacks for every attempt.
- Other (please describe)

**Recommended: A.** You can watch the retry happen in the terminal, which is the point of this module, and it stays short.

[Answer]: A

### Q5. Should I add tests of my own, in a new file `tests/test_module1_extra.py`?
The locked file `tests/test_module1.py` is never changed.

- A. No extra tests; the 6 locked tests cover the module.
- B. Add tests only for your answers to Q2 and Q3 (missing key, missing text and counts). They need no key.
- C. Add B, plus a test that the waits grow between attempts.
- D. Add C, plus a test that the key never appears in the log.
- Other (please describe)

**Recommended: B.** The locked tests don't cover the choices you make in Q2 and Q3, and two or three short tests prove them.

[Answer]: B

### Q6. The audit trail has two problems from the earlier session. May I fix them?
I found these in `guide-docs/audit.md`:
1. The first entry is not the exact prompt: it says "`usage_metadata` `prompt_token_count`" where your prompt says "`usage_metadata` (`prompt_token_count`", and blank lines were added between lines.
2. Its timestamp `2026-12-05T12:21:19Z` is later than the real UTC time now (`2026-12-05T07:17:40Z` from `date -u`), so it was probably your local time with a "Z" added.

The workflow says to append only, but the Finish checklist needs the first entry to be the exact prompt.

- A. Correct the first entry's prompt text and timestamp in place, and add a note in a new entry saying what was corrected and why.
- B. Leave the first entry as it is, and add a new entry with the exact prompt and a note about both problems.
- C. Leave everything as it is.
- D. Start a new `audit.md` and move the old one aside.
- Other (please describe)

**Recommended: B.** It keeps the record append-only and still holds your exact prompt; I have already added that entry (it quotes your message exactly), so B needs nothing more than the note.

[Answer]: B
