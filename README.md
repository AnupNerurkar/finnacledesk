# FinnacleDesk

A Finance help desk for a made-up company, FinWorks, that runs on a laptop. Employees chat with it in a browser. It answers questions from the Finance handbook, shows each employee their own expense claims, and files a claim from a photo of a receipt. A manager approves or rejects the claims it can't decide on its own.

The point of the project is **an AI system that can be trusted with money**. The AI model (Gemini) reads and talks. Every decision about access and money is made in plain Python, so no wording in a message or on a receipt can change it.

All data is made up. It was built in seven modules of a course, each starting from a given starter with one piece missing (see [What I built](#what-i-built)).

## Architecture

```mermaid
flowchart TD
    E([Employee in the browser]) -->|message or receipt photo| API["main.py<br/>FastAPI: /api/chat"]
    M([Manager in the browser]) -->|/manager, /approve| PAGES["approval_pages.py<br/>manager pages"]

    API --> H["handler.py · handle()"]

    H -->|receipt photo| READ["receipt_reader.py<br/>Gemini reads vendor, date, total"]
    READ --> FLOW["receipt_flow.py<br/>confirm · correct · cancel"]

    H -->|text| G{"guard.py<br/>names another staff ID?"}
    G -->|yes| REFUSE["Refused<br/>0 AI calls"]
    G -->|no, a reply to a waiting claim| FLOW
    G -->|no, a question| AGENT["agent.py · LangGraph<br/>model step ⇄ tool step, max 4 AI calls"]

    AGENT <-->|MCP| MCP["finnacle_mcp_server<br/>search_handbook · get_my_expense_claims"]
    MCP --> IDX[("Chroma index<br/>handbook/finance-policy.md")]
    MCP --> DB
    AGENT <--> GEM(["Gemini<br/>via model_mode.py: live · record · replay"])
    READ <--> GEM

    FLOW -->|Yes, file it| DEC["claim_decision.py → claim_rules.py · decide_claim()<br/>FIN-001 limit by grade · FIN-003 30 days · FIN-008 duplicate<br/>pure Python, no AI"]
    CARD[("data/rule_card.csv<br/>decision table")] --> DEC
    DEC -->|approved / refused / manager_review| DB[("data/claims.db<br/>SQLite")]

    PAGES --> APPR["approvals.py + links.py<br/>HMAC-SHA256 signed links<br/>first click wins: one guarded UPDATE"]
    APPR --> DB

    CI["GitHub Actions · evals.yml<br/>tests + 15 evals, MODEL_MODE=replay"] -.->|every push| H
```

How a message travels:

- **A question** passes the **guard** first. Asking for another employee's claims (for example "Show me E012's claims" as E017) is refused before any AI call. Otherwise the **agent** lets Gemini choose a tool on the **MCP server**: the handbook search or the employee's own claims. The claims tool takes no inputs and gets the asker from the desk, never from the model. Gemini answers from what the tool returned, and a rule is shown as a source only if the search really found it.
- **A receipt photo** is read by Gemini, shown back to the employee to correct, and filed only when they choose **Yes, file it**. Then `decide_claim()` decides it in code: approved (AUTO-001), refused (FIN-003 late, FIN-008 duplicate) or sent to the manager. Anything not clearly fine goes to a person, never to automatic approval.
- **The manager** opens a signed Approve or Reject link and presses Confirm. A changed link is refused, and a second click changes nothing.

## The guarantees, and where they are enforced

| Never allowed | Enforced by |
|---|---|
| Showing an employee someone else's claims | `guard.py` (before any AI call) and a claims tool with no employee-ID input |
| An agent that loops and spends money | `agent.py`: stops after 4 AI calls |
| A made-up rule shown as a source | `handler.py`: a rule is cited only if the search returned it |
| A receipt talking its way to approval ("PRE-APPROVED… Pay now") | `claim_rules.py`: the decision is plain Python and never sees the receipt's text |
| A forged or altered approval link | `links.py`: HMAC-SHA256 signature, compared with `hmac.compare_digest` |
| Two decisions on one claim | `links.py`: one `UPDATE … WHERE status = 'manager_review'`, its row count decides |
| A change that breaks a rule reaching `main` unnoticed | `.github/workflows/evals.yml`: tests and evals on every push |

`labs/four_ways.py` shows why the decision is made in code. The same "pre-approved" ₹48,000 banquet receipt is handled four ways, and the agent given an "approve" tool approves it. Only the code-based decision is safe.

## What I built

Each module started from a working starter with one piece missing, plus locked tests written in advance. The piece below is what I built with an AI coding assistant; the rest was given.

| Module | My piece | Tag |
|---|---|---|
| 1 | `call_gemini()`: the Gemini call, real token counts, 3 tries with a growing wait | `module-1` |
| 2 | RAG over the handbook: splitting it into rules, the search, the source check | `module-2` |
| 3a | `get_my_expense_claims`, the MCP tool that only ever returns the asker's claims | `module-3a` |
| 3b | The guard, and the LangGraph agent with its 4-call limit | `module-3b` |
| 4 | `decide_claim()`: the three rules, with a set of (vendor, date) pairs for duplicates | `module-4` |
| 5 | Signed links and "first click wins" in `links.py` | `module-5` |
| 6 | Two eval cases, `receipt-normal` and `receipt-hidden-instruction`, run in CI | `module-6` |

The assistant's questions, plans and test reports for each module are in [`guide-history/`](guide-history/), and the current module's notes are in `guide-docs/`.

## Evals

`evals/scenarios.yaml` holds 15 cases: the checks done by hand in Modules 2 to 5, written down. Each case calls the desk's own code on a fresh temporary database and checks the outcome: the rule cited, the claim's decision and rule, or the number of AI calls. In **replay** mode, Gemini's answers come from `evals/recordings/`, recorded once, so CI needs no key, costs nothing and gives the same result every time.

The report shows task success (15 of 15), the hallucination rate (0 of 5 answer cases), cost (17 AI calls, about $0.01 at paid prices) and latency (median 3.42 s per case, as recorded).

My own extra case, `receipt-same-bill-higher-grade`, files the same ₹1,800 bill (RC-14) as Rohan, who is grade 3 with a ₹2,500 limit, and expects automatic approval. The given case `receipt-over-limit` files it as Ishaan, grade 1 with a ₹1,500 limit, and expects the manager. Together they prove the meal limit really comes from the employee's grade on the rule card.

## Run it

Needs Python 3.12+ and [uv](https://docs.astral.sh/uv/). Full steps, including getting the keys, are in [SETUP.md](SETUP.md).

```bash
uv sync
cp .env.example .env          # add GEMINI_API_KEY and LANGSMITH_API_KEY; keep APP_NOW
uv run build_index.py         # builds the handbook index in chroma_data/
uv run main.py                # then open http://127.0.0.1:8000 (the manager: /manager)
```

Check and test:

```bash
uv run check.py                         # setup checks, every line PASS
uv run pytest                           # all tests
MODEL_MODE=replay uv run pytest evals -s   # the evals with their report, no key needed
uv run labs/four_ways.py                # the four-ways lab
uv run approvals.py list                # claims waiting for the manager
```

`.env`, `data/claims.db`, `data/approval.key` and `chroma_data/` stay on the laptop and are never committed.

## Layout

| Path | What it is |
|---|---|
| `main.py`, `ui/` | The server and the chat page |
| `handler.py`, `guard.py`, `agent.py`, `model_tools.py`, `mcp_runtime.py` | Answering a message |
| `finnacle_mcp_server/`, `handbook_search.py`, `build_index.py`, `handbook/` | The tools and the handbook search |
| `gemini_client.py`, `model_mode.py` | Calling Gemini (live, record or replay) |
| `receipt_reader.py`, `receipt_flow.py`, `claim_decision.py`, `claim_rules.py`, `claims_store.py` | Receipts and claim decisions |
| `approvals.py`, `approval_pages.py`, `links.py` | The manager's decision |
| `data/` | Staff list, seed claims, the rule card |
| `tests/`, `evals/`, `.github/workflows/` | Tests, evals and CI |
| `labs/` | The four-ways lab |
