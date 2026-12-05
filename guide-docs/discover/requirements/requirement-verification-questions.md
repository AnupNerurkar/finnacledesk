# Module 2: Requirement verification questions

The student asked Claude to approve every stage and finish ("just approve and finish", 2026-12-05T10:45:10Z). Each answer below is therefore the suggested answer from the student guide (page 02, Stop 1), filled in by Claude under that instruction. The student can change any answer at review.

## Assumptions
- The saved handbook in `handbook/finance-policy.md` holds the 12 rules; the download in `build_index.py` falls back to it.
- `clean_markdown()` runs before `split_into_rules()`, and the given `RULE_ID_PATTERN` still matches the headings it leaves.
- Chroma's collection uses cosine distance (`hnsw:space: cosine`), as the given `build_index()` sets it.
- `TOP_K` is 5, as given.

## Question 1: Where does each rule's text end?
A) At the next rule heading (one `RULE_ID_PATTERN` matches), or at the end of the handbook (recommended: the guide's answer; no rule can run into the next rule, and the section text after FIN-014 and AUTO-001 stays searchable inside them)
B) At the next Markdown heading of any level
C) At the next blank line
D) After a fixed number of characters
E) Other (please describe)

[Answer]: A. From the end of its heading (found with the given RULE_ID_PATTERN) to the next rule heading, or to the end of the handbook, with spaces trimmed, so it never runs into the next rule.

## Question 2: What about a section with no valid rule ID?
A) Skip it (recommended: only real rules can be cited as sources)
B) Index it with a made-up ID
C) Stop with an error
D) Merge it into the previous rule on purpose
E) Other (please describe)

[Answer]: A. Skip it.

## Question 3: How is Chroma's distance turned into a score?
A) 1 minus the cosine distance, kept between 0 and 1 (recommended: a higher score then always means a closer match)
B) The raw distance
C) 1 divided by (1 + distance)
D) Rank position only
E) Other (please describe)

[Answer]: A. 1 minus the cosine distance, kept between 0 and 1.

## Question 4: How does found_rule_ids() pick the IDs, and what if the reply names an ID twice?
A) Plain Python: each ID once, in the order the reply first names it, and only IDs the search returned (recommended: a check in code gives the same result every time, and a made-up ID can never become a source)
B) Ask Gemini which rules it cited
C) Every ID in the reply, duplicates included
D) The search's IDs, whether or not the reply names them
E) Other (please describe)

[Answer]: A. Each ID once, in the order the reply first names it, and only IDs the search returned. Plain Python, no AI call.

## Question 5: Should rule IDs match case-sensitively?
A) Yes, an exact match, as the given RULE_ID pattern in handbook_search.py does (recommended: rule IDs are always capitals)
B) No, ignore case
C) Match on the number only
D) Match partial IDs
E) Other (please describe)

[Answer]: A. Yes, an exact match, as the given RULE_ID pattern in handbook_search.py does.

## Question 6: What if the search finds nothing, or the index hasn't been built?
A) Empty list only when the search finds nothing; a missing index lets the given open_collection() error through (recommended: a missing index is a setup mistake you should see)
B) Empty list in every case
C) Fall back to a keyword search
D) Build the index automatically
E) Other (please describe)

[Answer]: A. Return an empty list only when the search finds nothing. If the index hasn't been built, the given open_collection() raises a clear error asking to run build_index.py, and search() doesn't catch that error, so I see it. Passages come back best first, in the order Chroma returns them.
