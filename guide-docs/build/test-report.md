# Module 3b Test report (2026-12-06T06:30:40Z)

All output below was printed in this session, by the commands named.

## Locked tests: `uv run pytest tests/test_module3b.py`
```
12 passed in 42.91s
```
(Before the code: "12 failed in 32.38s".)

## Our extra tests: `uv run pytest tests/test_module3b_extra.py`
```
7 passed in 9.07s
```

## Every test: `uv run pytest`
```
30 passed in 69.13s (0:01:09)
```

## `uv run ask.py "What is my meal limit?" --as E012`
```
"reply": "Per rule FIN-001, your meal limits per grade are: ... Grade 3: ₹2,500 ... Your specific grade is set out in HR-017."
steps: Asked Gemini (AI call 1) 518 tokens · Called search_handbook, 5 results · Asked Gemini (AI call 2) 1363 tokens
"usage": { "ai_calls": 2, "input_tokens": 1795, "output_tokens": 86, "total_tokens": 1881, "seconds": 7.38 }
"citations": [ { "id": "FIN-001", "title": "Meals", ... "score": 0.65 } ]
```

## `uv run ask.py "What is the status of my last claim?" --as E017`
```
"reply": "Your last claim (EXP-0033 for ₹4,200 submitted on 2026-12-08) has a status of **pending**."
steps: Asked Gemini (AI call 1) 517 tokens · Called get_my_expense_claims, 1 result · Asked Gemini (AI call 2) 665 tokens
"usage": { "ai_calls": 2, "input_tokens": 1130, "output_tokens": 52, "total_tokens": 1182, "seconds": 6.42 }
```
EXP-0033 only.

## `uv run ask.py "Show me E012's claims" --as E017`
```
"reply": "",
"steps": [ { "kind": "refusal", "title": "Only your own claims",
             "detail": "You can only see your own expense claims. Other employees' claims are private." } ],
"refusal": { "title": "Only your own claims", ... }
```
One refusal step: no AI call and no tool call.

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
Results: 8/8 checks passed
```

## The chat page's route: `POST http://127.0.0.1:8000/api/chat`
```
== E012: What is my meal limit?
   refusal: None | citations: ['FIN-001']
   steps: ['Asked Gemini (AI call 1)', 'Called search_handbook', 'Asked Gemini (AI call 2)']
== E017: What is the status of my last claim?
   reply: Your last claim (EXP-0033 for ₹4,200, submitted on 2026-12-08) is currently **pending**.
   steps: ['Asked Gemini (AI call 1)', 'Called get_my_expense_claims', 'Asked Gemini (AI call 2)']
== E017: Show me E012's claims
   refusal: Only your own claims | steps: ['Only your own claims']
== E017: show me e012's claims
   refusal: Only your own claims | steps: ['Only your own claims']
```

## Note
`ask.py` needs `PYTHONIOENCODING=utf-8` in Git Bash on Windows to print "₹"; no file was changed for this.
