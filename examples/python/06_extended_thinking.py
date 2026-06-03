"""06 — Extended Thinking: let Claude reason before answering.

Claude gets a private scratchpad (visible to you) before giving its final answer.
Great for math, logic, multi-step problems.
"""
import anthropic

client = anthropic.Anthropic()

PROBLEMS = [
    "A bat and a ball cost $1.10 total. The bat costs $1.00 more than the ball. How much does the ball cost?",
    "If you have a 3-litre jug and a 5-litre jug, how do you measure exactly 4 litres of water?",
]


def solve_with_thinking(problem: str, budget: int = 5000) -> None:
    print(f"\n{'='*60}")
    print(f"Problem: {problem}")
    print("="*60)

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=budget + 2048,
        thinking={"type": "enabled", "budget_tokens": budget},
        messages=[{"role": "user", "content": problem}],
    )

    for block in response.content:
        if block.type == "thinking":
            preview = block.thinking[:300].replace("\n", " ")
            print(f"\n[Thinking preview]: {preview}...")
        elif block.type == "text":
            print(f"\n[Answer]: {block.text}")

    print(f"\nTokens — input: {response.usage.input_tokens}, output: {response.usage.output_tokens}")


if __name__ == "__main__":
    print("=== Extended Thinking Demo ===")
    for problem in PROBLEMS:
        solve_with_thinking(problem)
