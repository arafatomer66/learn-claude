// 03 — Tool Use: give Claude functions it can call
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const tools = [
  {
    name: "get_weather",
    description: "Get the current weather for a city.",
    input_schema: {
      type: "object",
      properties: {
        city: { type: "string", description: "City name" },
        unit: {
          type: "string",
          enum: ["celsius", "fahrenheit"],
          description: "Temperature unit",
        },
      },
      required: ["city"],
    },
  },
];

function getWeather(city, unit = "celsius") {
  // Fake data — replace with a real weather API
  return { city, temperature: 22, unit, condition: "sunny" };
}

function dispatchTool(name, inputs) {
  if (name === "get_weather") return getWeather(inputs.city, inputs.unit);
  throw new Error(`Unknown tool: ${name}`);
}

async function runAgent(userMessage) {
  const messages = [{ role: "user", content: userMessage }];

  while (true) {
    const response = await client.messages.create({
      model: "claude-sonnet-4-6",
      max_tokens: 1024,
      tools,
      messages,
    });

    messages.push({ role: "assistant", content: response.content });

    if (response.stop_reason === "end_turn") {
      const textBlock = response.content.find((b) => b.type === "text");
      return textBlock?.text ?? "(no text)";
    }

    if (response.stop_reason === "tool_use") {
      const toolResults = [];
      for (const block of response.content) {
        if (block.type === "tool_use") {
          console.log(`  → Calling ${block.name}(${JSON.stringify(block.input)})`);
          const result = dispatchTool(block.name, block.input);
          toolResults.push({
            type: "tool_result",
            tool_use_id: block.id,
            content: JSON.stringify(result),
          });
        }
      }
      messages.push({ role: "user", content: toolResults });
    }
  }
}

console.log("=== Tool Use Agent ===");
const answer = await runAgent("What's the weather in London?");
console.log(`\nFinal answer:\n${answer}`);
