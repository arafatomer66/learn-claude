"""01 — Hello Claude: basic message, multi-turn, and token counting."""
import anthropic

client = anthropic.Anthropic()


def single_message():
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=256,
        messages=[{"role": "user", "content": "What is Claude?"}],
    )
    print("=== Single Message ===")
    print(response.content[0].text)
    print(f"Tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out\n")


def multi_turn():
    print("=== Multi-turn Conversation ===")
    messages = []

    turns = [
        "My favourite programming language is Python.",
        "What's my favourite language?",
    ]

    for user_msg in turns:
        messages.append({"role": "user", "content": user_msg})
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=128,
            messages=messages,
        )
        assistant_text = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_text})
        print(f"User: {user_msg}")
        print(f"Claude: {assistant_text}\n")


def count_tokens():
    print("=== Token Counting ===")
    result = client.messages.count_tokens(
        model="claude-sonnet-4-6",
        messages=[{"role": "user", "content": "Hello, how are you today?"}],
    )
    print(f"Input tokens: {result.input_tokens}")


if __name__ == "__main__":
    single_message()
    multi_turn()
    count_tokens()
