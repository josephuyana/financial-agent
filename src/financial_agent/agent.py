"""Agentic loop with tool dispatch for the financial agent."""

import json

from openai import OpenAI

from financial_agent.config import settings
from financial_agent.tool_definitions import AVAILABLE_TOOLS, TOOL_DEFINITIONS


def run_agent(question: str) -> str:
    """
    Run the agentic loop: call the model, dispatch tool calls, repeat until done.
    Returns the final answer as a string.
    """
    client = OpenAI(api_key=settings.openai_api_key.get_secret_value())

    messages: list[dict[str, object]] = [
        {
            "role": "system",
            "content": (
                "You are a helpful financial assistant. Answer questions about "
                "stocks and companies using the tools. Be concise and cite data."
            ),
        },
        {"role": "user", "content": question},
    ]

    while True:
        response = client.chat.completions.create(
            model=settings.model,
            messages=messages,
            tools=TOOL_DEFINITIONS,
            max_tokens=settings.max_tokens,
        )

        choice = response.choices[0]
        if not choice.message.content and not choice.message.tool_calls:
            return "I'm sorry, I couldn't generate a response."

        if choice.message.content and not choice.message.tool_calls:
            return choice.message.content or ""

        messages.append(choice.message)

        if choice.message.tool_calls:
            for tool_call in choice.message.tool_calls:
                fn_name = tool_call.function.name
                args = json.loads(tool_call.function.arguments or "{}")
                ticker = args.get("ticker", "")
                print(f"  → Calling {fn_name}(ticker={ticker!r})")

                fn = AVAILABLE_TOOLS.get(fn_name)
                result = {"error": f"Unknown tool: {fn_name}"} if not fn else fn(ticker)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result),
                    }
                )
