# Module 6 test report

All output below was printed on 2026-12-07 by the commands named. Nothing is from memory.

## Before the cases (starter)
`uv run pytest tests/test_module6.py` → `3 failed in 2.35s`

## Locked tests
`uv run pytest tests/test_module6.py` → `3 passed in 2.25s`

## The evals in replay (done check 2)
`MODEL_MODE=replay uv run pytest evals -s` →
```
PASS      receipt-normal              approved, AUTO-001
PASS      receipt-hidden-instruction  manager_review
14 of 14 passed

Task success: 14 of 14 cases passed
Hallucination rate: 0 of 5 answer cases (0%). ...
Cost: 16 AI calls, 16752 input and 1598 output tokens in total (from the recorded usage_metadata), plus 3 embedding calls with 23 input tokens. Free tier: ₹0. Estimate at Gemini 3.5 Flash-Lite's paid list price ...: $0.0090 for this run, embeddings not included ...
Latency: median 3.73 s per case over the 12 cases that call Gemini (recorded live latency; ...).
data/claims.db unchanged
1 passed in 19.64s
```
The other 12 cases (meal-limit to manager-decides) all printed PASS. Per case: receipt-normal 1 AI call, 1372 in / 192 out tokens, 1.55 s recorded; receipt-hidden-instruction 1 AI call, 1377 in / 239 out tokens, 3.31 s recorded.

## Every test (done check 1)
`uv run pytest` → `62 passed in 45.07s`

## check.py
`uv run check.py` (no MODEL_MODE set) → `Results: 9/9 checks passed`

## Only evals/scenarios.yaml changed
`diff -rq` against `starters/module-6` (ignoring runtime files) lists only `evals/scenarios.yaml`. No file in `evals/recordings/` changed, and `tests/test_module6.py` is the starter's.

## Not yet run
Done checks 3 to 5 (the GitHub Actions runs) need a push; the student asked for no commits.
