"""02 — Streaming: receive tokens as they are generated."""
import anthropic

client = anthropic.Anthropic()


def stream_text():
    print("=== Streaming Response ===")
    with client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[{"role": "user", "content": "Write a short poem about the ocean."}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

    final = stream.get_final_message()
    print(f"\n\nStop reason: {final.stop_reason}")
    print(f"Tokens: {final.usage.input_tokens} in / {final.usage.output_tokens} out")


def stream_raw_events():
    print("\n=== Raw Event Types ===")
    seen_types = set()
    with client.messages.stream(
        model="claude-haiku-4-5-20251001",
        max_tokens=64,
        messages=[{"role": "user", "content": "Say hi in one sentence."}],
    ) as stream:
        for event in stream:
            if event.type not in seen_types:
                print(f"Event type: {event.type}")
                seen_types.add(event.type)


if __name__ == "__main__":
    stream_text()
    stream_raw_events()
