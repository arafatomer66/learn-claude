"""05 — Prompt Caching: cache a large context and reuse it cheaply.

The first call creates the cache (full price + small surcharge).
Subsequent calls hit the cache and pay ~10% of normal input price.
"""
import anthropic

client = anthropic.Anthropic()

# Simulate a large document (repeat to hit the 1024-token minimum)
LARGE_DOCUMENT = (
    "The Python programming language was created by Guido van Rossum "
    "and first released in 1991. Python emphasizes code readability and "
    "uses significant indentation. It supports multiple programming "
    "paradigms including procedural, object-oriented, and functional. "
) * 80  # ~1200 tokens


def ask_with_cache(question: str, call_number: int) -> None:
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=256,
        system=[
            {
                "type": "text",
                "text": LARGE_DOCUMENT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": question}],
    )

    usage = response.usage
    print(f"\n--- Call {call_number} ---")
    print(f"Q: {question}")
    print(f"A: {response.content[0].text}")
    print(f"Tokens — input: {usage.input_tokens}, "
          f"cache_created: {usage.cache_creation_input_tokens}, "
          f"cache_read: {usage.cache_read_input_tokens}, "
          f"output: {usage.output_tokens}")


if __name__ == "__main__":
    print("=== Prompt Caching Demo ===")
    print(f"Document length: ~{len(LARGE_DOCUMENT.split())} words\n")

    ask_with_cache("Who created Python?", 1)           # cache MISS — creates cache
    ask_with_cache("When was Python first released?", 2)  # cache HIT
    ask_with_cache("What paradigms does Python support?", 3)  # cache HIT
