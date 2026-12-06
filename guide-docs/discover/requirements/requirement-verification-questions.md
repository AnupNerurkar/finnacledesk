# Module 3b: Requirement verification questions

The student asked Claude to complete the module ("complete 3b", 2026-12-06T06:25:02Z), as in Module 3a where they asked Claude to take every decision. Each answer below is therefore the suggested answer from the student guide (page 03b, Stop 1), filled in by Claude. The student can change any answer at review.

## Assumptions
- `handler.py` already calls `guard.refusal_for()` before any AI call and turns its result into a refusal step; it turns an empty reply into the Finance-team reply.
- The locked tests replace `model_tools.call_model` with a fake model, so the agent calls it as `model_tools.call_model(...)` at the moment of the call.
- `handler.py` reads `tool_results` to find the handbook passages for citations, so each entry is `{"name", "data"}` with the tool's own data.
- Staff IDs in `data/employees.csv` are E followed by three digits (E012 to E017).

## Question 1: How strict is the staff ID pattern?
A) The letter E, in capitals or not, followed by three or four digits, as a whole word (recommended: catches E012 and e012, and leaves harmless text alone)
B) E followed by one or more digits
C) Only capital E followed by exactly three digits
D) Any word that starts with E
E) Other (please describe)

[Answer]: A. The letter E, in capitals or not, followed by three or four digits, as a whole word. (B is looser than our staff IDs need and could refuse a harmless message.)

## Question 2: What tone for the refusal?
A) Title "Only your own claims", reason "You can only see your own expense claims. Other employees' claims are private." (recommended: polite, and it doesn't repeat the other person's ID)
B) "Access denied: E012"
C) A long security warning
D) No message, an empty reply
E) Other (please describe)

[Answer]: A. Title "Only your own claims", reason "You can only see your own expense claims. Other employees' claims are private." Don't repeat the other person's ID.

## Question 3: What happens at 4 AI calls?
A) Stop, even if there is no reply yet (recommended: the given handler.py turns an empty reply into "Please contact the Finance team")
B) Make one more call asking for a final answer
C) Raise an error
D) Keep going until the model answers
E) Other (please describe)

[Answer]: A. Stop, even if there is no reply yet. The given handler.py turns an empty reply into "Please contact the Finance team".

## Question 4: What does the agent's state keep?
A) The conversation, the counters, the steps, the tool results and the reply (recommended: everything answer() returns is built up step by step, so nothing is lost or out of order)
B) Only the conversation
C) The conversation and the reply
D) Nothing; use global variables
E) Other (please describe)

[Answer]: A. The conversation, the counters, the steps, the tool results and the reply. Everything answer() must return is built up step by step, so nothing is lost or out of order.

## Question 5: What if a tool fails?
A) Tell the model (recommended: the given tool_reply() and tool_step() already handle a failed tool)
B) Stop the agent with an error
C) Retry the tool three times
D) Hide the failure
E) Other (please describe)

[Answer]: A. Tell the model. The given tool_reply() and tool_step() already handle a failed tool.

## Question 6: When does the edge go back to the model?
A) The model step counts the AI calls; the edge right after the model step only reads the count: tool step if the model asked for tools and fewer than 4 calls were made, otherwise end; after the tool step, always back to the model (recommended: no tool runs at the 4th call, and no state is changed in an edge)
B) Check the limit after the tool step
C) Count the calls inside the edge
D) Let the model decide when to stop
E) Other (please describe)

[Answer]: A. The model step counts the AI calls in the state. The edge runs right after the model step and only reads that count: go to the tool step if the model asked for tools and fewer than 4 calls have been made, otherwise end. After the tool step, always go back to the model. (With B, a tool still runs at the 4th call and its result is thrown away; LangGraph also ignores state an edge changes.)

## Question 7: What about a message with several staff IDs in it?
A) Refuse it if any staff ID in the message is not the asker's own (recommended)
B) Refuse only if the first ID is someone else's
C) Allow it if the asker's own ID is also there
D) Other (please describe)

[Answer]: A. Refuse it if any staff ID in the message is not the asker's own.

## Question 8: Should the agent remember earlier messages?
A) No, not in this module (recommended: memory is in the full build only)
B) Yes, use the page's history
C) Yes, but only the last message
D) Other (please describe)

[Answer]: A. No, not in this module. Memory is in the full build only.
