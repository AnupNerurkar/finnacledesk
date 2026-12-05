"""The Gemini call (Module 1). The tracing and the error type are given; call_gemini() is yours to fill.

handler.py calls call_gemini(message_text, system_instruction) for every message, and shows the
reply and the token counts under the answer in the chat page.
"""

import logging
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types
from langsmith import traceable
from tenacity import retry, stop_after_attempt, wait_exponential

load_dotenv()  # the keys come from .env; never print them

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)

MODEL_NAME = "gemini-3.5-flash-lite"


class GeminiAPIError(Exception):
    """Raised when Gemini still fails after the retries. handler.py turns it into a friendly reply."""


# Given: LangSmith records each call as an AI step, with its model, tokens and cost.
# It reads the token counts from the "usage_metadata" in the dict you return.
@traceable(run_type="llm", name="gemini_call",
           metadata={"ls_provider": "google_genai", "ls_model_name": MODEL_NAME})
def call_gemini(message_text: str, system_instruction: str) -> dict:
    """Ask Gemini one question and return its answer with the real token counts.

    Use genai.Client(api_key=os.getenv("GEMINI_API_KEY")) and client.models.generate_content(), with
    model=MODEL_NAME, contents=message_text and
    config=types.GenerateContentConfig(system_instruction=system_instruction).

    If a call fails, try again: at most 3 attempts in all, waiting a little longer each time
    (for example with tenacity: stop_after_attempt(3), wait_exponential(multiplier=1, min=1, max=4)).
    If all 3 attempts fail, raise GeminiAPIError with a short message.

    Return a dict with:
    - reply: the answer's text ("" if there is none);
    - usage_metadata: {"input_tokens", "output_tokens", "total_tokens"}, read from the response's
      usage_metadata (prompt_token_count, candidates_token_count, total_token_count);
    - duration: the seconds the call took, including any retries.
    """
    from tenacity import RetryError  # tenacity raises this when it gives up after the last attempt

    # Step 1: a missing key can never work, so fail at once instead of retrying. The key is never logged.
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        logger.error("GEMINI_API_KEY is not set in .env")
        raise GeminiAPIError("GEMINI_API_KEY is not set")

    # Step 2: start the clock before the first attempt, so the duration includes any waits.
    start = time.perf_counter()

    # Step 3: tenacity calls this after every failed attempt, so each failure shows in the terminal.
    def _log_failed_attempt(retry_state) -> None:
        error = retry_state.outcome.exception()
        logger.warning("Gemini attempt %d of 3 failed: %s: %s",
                       retry_state.attempt_number, type(error).__name__, error)

    # Step 4: one attempt. tenacity runs it up to 3 times, waiting about 1 s, then 2 s, between them.
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4),
           after=_log_failed_attempt)
    def _ask_gemini_once():
        client = genai.Client(api_key=api_key)
        return client.models.generate_content(
            model=MODEL_NAME,
            contents=message_text,
            config=types.GenerateContentConfig(system_instruction=system_instruction),
        )

    # Step 5: after 3 failures, turn tenacity's RetryError into the error handler.py knows how to answer.
    try:
        response = _ask_gemini_once()
    except RetryError as err:
        last_error = err.last_attempt.exception()
        logger.error("Gemini failed after 3 attempts: %s: %s", type(last_error).__name__, last_error)
        raise GeminiAPIError("Gemini did not answer after 3 attempts") from err

    # Step 6: the answer and the real token counts, exactly as Gemini reports them.
    # Only a count that Gemini leaves out (None) becomes 0; nothing is estimated.
    reply = response.text or ""
    usage = response.usage_metadata
    usage_metadata = {
        "input_tokens": getattr(usage, "prompt_token_count", None) or 0,
        "output_tokens": getattr(usage, "candidates_token_count", None) or 0,
        "total_tokens": getattr(usage, "total_token_count", None) or 0,
    }

    # Step 7: the dict handler.py reads; @traceable sends usage_metadata to LangSmith for the cost.
    return {
        "reply": reply,
        "usage_metadata": usage_metadata,
        "duration": time.perf_counter() - start,
    }
