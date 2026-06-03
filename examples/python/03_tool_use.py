"""03 — Tool Use: give Claude functions it can call."""
import anthropic
import json

client = anthropic.Anthropic()

tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "description": "Temperature unit"},
            },
            "required": ["city"],
        },
    },
    {
        "name": "get_time",
        "description": "Get the current time in a timezone.",
        "input_schema": {
            "type": "object",
            "properties": {
                "timezone": {"type": "string", "description": "Timezone, e.g. 'UTC', 'America/New_York'"},
            },
            "required": ["timezone"],
        },
    },
]


def get_weather(city: str, unit: str = "celsius") -> dict:
    # Fake data — replace with a real weather API
    return {"city": city, "temperature": 22, "unit": unit, "condition": "sunny"}


def get_time(timezone: str) -> dict:
    from datetime import datetime, timezone as tz
    import zoneinfo
    try:
        now = datetime.now(zoneinfo.ZoneInfo(timezone))
        return {"timezone": timezone, "time": now.strftime("%H:%M:%S"), "date": now.strftime("%Y-%m-%d")}
    except Exception as e:
        return {"error": str(e)}


def dispatch_tool(name: str, inputs: dict) -> str:
    if name == "get_weather":
        return json.dumps(get_weather(**inputs))
    if name == "get_time":
        return json.dumps(get_time(**inputs))
    return json.dumps({"error": f"Unknown tool: {name}"})


def run_agent(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            return next(b.text for b in response.content if b.type == "text")

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"  → Calling {block.name}({block.input})")
                    result = dispatch_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    print("=== Tool Use Agent ===")
    answer = run_agent("What's the weather in Tokyo and what time is it in Tokyo right now?")
    print(f"\nFinal answer:\n{answer}")
