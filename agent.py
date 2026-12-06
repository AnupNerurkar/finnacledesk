"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import Any, TypedDict

from google.genai import types
from langgraph.graph import END, START, StateGraph
from mcp import ClientSession

import model_tools  # noqa: F401

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """Everything answer() returns is built up here, one step at a time."""
    contents: list[types.Content]  # the conversation sent to Gemini
    tool_calls: list[Any]          # the tools the model asked for in its last reply
    ai_calls: int
    input_tokens: int
    output_tokens: int
    total_tokens: int
    steps: list[dict]              # the "What I did" lines, in the order they happened
    tool_results: list[dict]       # {"name": tool name, "data": what the tool returned}
    reply: str


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    tools = await model_tools.list_tools(session)

    async def model_turn(state: AgentState) -> dict:
        """The model step: one AI call. It is the only place the AI calls are counted."""
        # Looked up on model_tools at call time, so the tests' fake model is the one used.
        result = await model_tools.call_model(state["contents"], tools)
        usage = result["usage_metadata"]
        ai_calls = state["ai_calls"] + 1
        return {
            "contents": state["contents"] + [result["content"]],  # Gemini's own reply, unchanged
            "tool_calls": result["tool_calls"],
            "ai_calls": ai_calls,
            "input_tokens": state["input_tokens"] + usage["input_tokens"],
            "output_tokens": state["output_tokens"] + usage["output_tokens"],
            "total_tokens": state["total_tokens"] + usage["total_tokens"],
            "steps": state["steps"] + [model_tools.ai_step(ai_calls, result)],
            "reply": result["text"],
        }

    async def run_tools(state: AgentState) -> dict:
        """The tool step: run every tool the model asked for, as the asker, and tell the model."""
        steps, tool_results, pairs = list(state["steps"]), list(state["tool_results"]), []
        for call in state["tool_calls"]:
            start = time.time()
            try:
                result = await model_tools.call_tool(session, call.name, dict(call.args or {}), asker_id)
                tool_results.append({"name": call.name, "data": result})
            except Exception as error:  # a failed tool is told to the model, not hidden
                result = error
            steps.append(model_tools.tool_step(call.name, result, round(time.time() - start, 2)))
            pairs.append((call, result))
        return {
            "contents": state["contents"] + [model_tools.tool_reply(pairs)],
            "tool_calls": [],
            "steps": steps,
            "tool_results": tool_results,
        }

    def next_step(state: AgentState) -> str:
        """The edge right after the model step. It only reads the state; it changes nothing."""
        if state["tool_calls"] and state["ai_calls"] < MAX_AI_CALLS:
            return "run_tools"
        return END

    graph = StateGraph(AgentState)
    graph.add_node("model_turn", model_turn)
    graph.add_node("run_tools", run_tools)
    graph.add_edge(START, "model_turn")
    graph.add_conditional_edges("model_turn", next_step, ["run_tools", END])
    graph.add_edge("run_tools", "model_turn")

    final = await graph.compile().ainvoke({
        "contents": [types.Content(role="user", parts=[types.Part(text=text)])],
        "tool_calls": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "steps": [],
        "tool_results": [],
        "reply": "",
    })
    return {
        "reply": final["reply"] if not final["tool_calls"] else "",  # stopped at the limit: no answer yet
        "steps": final["steps"],
        "ai_calls": final["ai_calls"],
        "input_tokens": final["input_tokens"],
        "output_tokens": final["output_tokens"],
        "total_tokens": final["total_tokens"],
        "tool_results": final["tool_results"],
    }
