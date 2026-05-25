import os
import anthropic
from dotenv import load_dotenv
from tools import web_search, read_url, save_report, TOOL_DEFINITIONS

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# ── Map tool names to actual Python functions ─────────────────
TOOL_MAP = {
    "web_search": web_search,
    "read_url": read_url,
    "save_report": save_report
}


def run_agent(user_query: str) -> dict:
    """
    Run the research agent on a user query.
    Returns a dict with the final answer and a log of steps taken.
    """
    messages = [{"role": "user", "content": user_query}]
    steps = []  # Track what the agent does so we can show it in the UI

    system_prompt = """You are a thorough research assistant. When given a topic or question:
1. Search the web for relevant information
2. Read the most promising sources in detail
3. Synthesise what you find into a clear, well-structured report
4. Save the report to a file
5. Return a comprehensive answer to the user

Always search first, then read at least 2-3 sources before writing your final answer."""

    print(f"\n🔍 Starting research on: {user_query}")

    # ── Agentic loop ──────────────────────────────────────────
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=4096,
            system=system_prompt,
            tools=TOOL_DEFINITIONS,
            messages=messages
        )

        # ── Check if Claude wants to use a tool ───────────────
        if response.stop_reason == "tool_use":
            # Add Claude's response to message history
            messages.append({
                "role": "assistant",
                "content": response.content
            })

            # Process each tool call
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    tool_name = block.name
                    tool_input = block.input

                    print(f"  🔧 Using tool: {tool_name} with {tool_input}")
                    steps.append({
                        "tool": tool_name,
                        "input": tool_input
                    })

                    # Call the actual Python function
                    tool_fn = TOOL_MAP[tool_name]
                    result = tool_fn(**tool_input)

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": str(result)
                    })

            # Add tool results back to messages
            messages.append({
                "role": "user",
                "content": tool_results
            })

        # ── Claude is done, return final answer ───────────────
        elif response.stop_reason == "end_turn":
            final_answer = ""
            for block in response.content:
                if hasattr(block, "text"):
                    final_answer += block.text

            print(f"\n✅ Research complete!")
            return {
                "answer": final_answer,
                "steps": steps
            }
