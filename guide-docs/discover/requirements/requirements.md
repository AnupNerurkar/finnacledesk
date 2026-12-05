# Module 2 Requirements: answers from the handbook (RAG)

## Goal
The desk answers Finance questions from the handbook, and shows as sources only the rules its search really found, so the finance team can check every answer.

## Functional requirements

**R1. Split the handbook into rules.** `split_into_rules(text)` in `build_index.py` returns one passage per rule (12 for the saved handbook), in handbook order. It finds each heading with the given `RULE_ID_PATTERN`: group 1 is the rule ID, group 2 the title. A rule's text runs from the end of its heading to the start of the next rule heading, or to the end of the handbook, with spaces trimmed. Each passage has `rule_id`, `title`, `text` and `full_content = f"{rule_id} {title}\n\n{text}"`. A section with no valid rule ID is skipped.
*Test:* the locked tests check 12 unique IDs, FIN-001's title "Meals", its "2,500" limit, and no "FIN-003" in its text; `uv run build_index.py` ends with "Rules indexed: 12".

**R2. Search by meaning.** `search(question)` in `handbook_search.py` uses the given `embed_question()` and `open_collection()`, asks Chroma for the `TOP_K` (5) closest passages, and returns them best first, in Chroma's order. Each has `rule_id`, `title`, `text`, `source` from the metadata, and `score` = 1 minus the cosine distance, kept between 0 and 1. If nothing is found, it returns an empty list.
*Test:* the locked tests (fake embedder, throwaway index) check FIN-003 first with a score above 0.99, scores best first and between 0 and 1, all fields present, and at most TOP_K passages.

**R3. Keep only rule IDs the search found.** `found_rule_ids(reply, passages)` is plain Python, with no AI call. It finds IDs in the reply with the given exact, case-sensitive `RULE_ID` pattern and keeps each ID once, in the order the reply first names it, and only if a passage has it.
*Test:* the locked tests check that `"Per FIN-099 and FIN-001 … (FIN-001)"` gives `["FIN-001"]`, and that `handle()` shows only FIN-001 as a source. Live: "What is my meal limit?" cites FIN-001, and "What does rule FIN-099 say?" shows no FIN-099 source.

## Guardrails
- **A made-up rule ID is never a source.** R3 checks each ID against the set of IDs the search returned (a set lookup is one step).
- **A missing index is never hidden.** `search()` doesn't catch the given `open_collection()` error "The handbook index is missing. Please run: uv run build_index.py". *Test:* done check 8, with the index renamed.
- **Given code is not changed:** the download, embedding and storing, `open_collection()`, `embed_question()`, `handler.py`, `tests/test_module2.py`, and the `chromadb==1.5.9` pin.
- **Keys stay in `.env`**, never printed. *Test:* the key check on the staged files.
