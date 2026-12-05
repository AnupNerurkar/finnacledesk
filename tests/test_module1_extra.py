"""Module 1: extra tests for the choices made in the requirements (Q2 and Q3).

Like the locked tests, these use a fake Gemini client, so they need no key and no network.
"""

from types import SimpleNamespace

import pytest
from google import genai

from gemini_client import GeminiAPIError, call_gemini


class FakeClient:
    """Stands in for genai.Client and returns whatever response the test sets."""

    response = None
    calls = 0

    def __init__(self, api_key=None, **kwargs):
        self.models = self

    def generate_content(self, model=None, contents=None, config=None, **kwargs):
        FakeClient.calls += 1
        return FakeClient.response


@pytest.fixture
def fake_gemini(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key-not-real")
    monkeypatch.setattr(genai, "Client", FakeClient)
    FakeClient.calls = 0

    def install(text, prompt=12, candidates=5, total=17):
        usage = SimpleNamespace(prompt_token_count=prompt, candidates_token_count=candidates,
                                total_token_count=total)
        FakeClient.response = SimpleNamespace(text=text, usage_metadata=usage)
        return FakeClient
    return install


def test_a_missing_key_fails_at_once_without_calling_gemini(fake_gemini, monkeypatch):
    client = fake_gemini("Hello from Gemini.")
    monkeypatch.setenv("GEMINI_API_KEY", "")
    with pytest.raises(GeminiAPIError, match="GEMINI_API_KEY is not set"):
        call_gemini("Hi", "Be brief.")
    assert client.calls == 0, "A missing key should fail before any attempt, with no retries."


def test_no_text_gives_an_empty_reply(fake_gemini):
    fake_gemini(None)
    assert call_gemini("Hi", "Be brief.")["reply"] == ""


def test_a_missing_count_becomes_zero_and_real_counts_are_kept(fake_gemini):
    fake_gemini("Hello from Gemini.", candidates=None)
    usage = call_gemini("Hi", "Be brief.")["usage_metadata"]
    assert usage == {"input_tokens": 12, "output_tokens": 0, "total_tokens": 17}
