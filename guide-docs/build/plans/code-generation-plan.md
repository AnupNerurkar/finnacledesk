# Module 2 Code generation plan

## Step 1: split_into_rules() in build_index.py
- [x] Find every heading with the given `RULE_ID_PATTERN.finditer(text)`; group 1 is the rule ID, group 2 the title.
- [x] Each rule's text is `text[match.end() : next_match.start()]` (or to the end of the handbook for the last rule), with `.strip()`. So each rule's text stops at the next rule heading and never holds it.
- [x] Build `{"rule_id", "title", "text", "full_content": f"{rule_id} {title}\n\n{text}"}` in handbook order. Text that no pattern match starts (the preamble, or a heading with no valid ID) is skipped.

## Step 2: search() in handbook_search.py
- [x] `vector = embed_question(question)`, then `collection = open_collection()`, both given and used as they are. The missing-index error is not caught.
- [x] `collection.query(query_embeddings=[vector], n_results=TOP_K, include=["metadatas", "distances"])`.
- [x] For each result, in Chroma's order (closest first): `score = min(1.0, max(0.0, 1.0 - distance))`, with `rule_id`, `title`, `text` and `source` from the metadata.
- [x] No results give an empty list.

## Step 3: found_rule_ids() in handbook_search.py
- [x] `found = {p["rule_id"] for p in passages}`: a set of the IDs the search returned.
- [x] Walk `RULE_ID.findall(reply)` (the given exact, case-sensitive pattern) and keep each ID that is in `found` and not yet kept, so the result is in the order the reply first names it. Plain Python, no AI call: a made-up ID such as FIN-099 is never in `found`, so it is never kept.

## Step 4: our own tests in tests/test_module2_extra.py
- [x] The tests listed in the execution plan.

## Step 5: run and report
- [x] `uv run pytest tests/test_module2.py` and `uv run pytest tests/test_module2_extra.py`
- [x] `uv run build_index.py` (ends with "Rules indexed: 12")
- [x] `uv run ask.py "What is my meal limit?" --as E012` and `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] `uv run check.py`
- [x] `POST /api/chat` on http://127.0.0.1:8000
- [x] Write `guide-docs/build/test-report.md` with the real output.
