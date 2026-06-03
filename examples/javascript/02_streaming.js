// 02 — Streaming: receive tokens as they are generated
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

async function streamText() {
  console.log("=== Streaming Response ===");

  const stream = await client.messages.stream({
    model: "claude-sonnet-4-6",
    max_tokens: 512,
    messages: [
      { role: "user", content: "Write a short poem about coding at night." },
    ],
  });

  for await (const chunk of stream) {
    if (
      chunk.type === "content_block_delta" &&
      chunk.delta.type === "text_delta"
    ) {
      process.stdout.write(chunk.delta.text);
    }
  }

  const finalMessage = await stream.finalMessage();
  console.log(`\n\nStop reason: ${finalMessage.stop_reason}`);
  console.log(
    `Tokens: ${finalMessage.usage.input_tokens} in / ${finalMessage.usage.output_tokens} out`
  );
}

await streamText();
