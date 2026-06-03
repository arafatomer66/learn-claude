// 01 — Hello Claude: basic message and multi-turn conversation
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

async function singleMessage() {
  const response = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 256,
    messages: [{ role: "user", content: "What is Claude?" }],
  });

  console.log("=== Single Message ===");
  console.log(response.content[0].text);
  console.log(
    `Tokens: ${response.usage.input_tokens} in / ${response.usage.output_tokens} out\n`
  );
}

async function multiTurn() {
  console.log("=== Multi-turn Conversation ===");
  const messages = [];

  const turns = [
    "My favourite language is TypeScript.",
    "What's my favourite language?",
  ];

  for (const userMsg of turns) {
    messages.push({ role: "user", content: userMsg });
    const response = await client.messages.create({
      model: "claude-sonnet-4-6",
      max_tokens: 128,
      messages,
    });
    const assistantText = response.content[0].text;
    messages.push({ role: "assistant", content: assistantText });
    console.log(`User: ${userMsg}`);
    console.log(`Claude: ${assistantText}\n`);
  }
}

await singleMessage();
await multiTurn();
