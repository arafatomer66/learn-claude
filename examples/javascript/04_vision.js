// 04 — Vision: send images to Claude
// Usage:
//   node 04_vision.js                  # uses a public URL
//   node 04_vision.js path/to/img.png  # uses a local file
import Anthropic from "@anthropic-ai/sdk";
import fs from "fs";
import path from "path";

const client = new Anthropic();

const EXAMPLE_URL =
  "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/PNG_transparency_demonstration_1.png/280px-PNG_transparency_demonstration_1.png";

async function describeUrl(url) {
  const response = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 512,
    messages: [
      {
        role: "user",
        content: [
          { type: "image", source: { type: "url", url } },
          { type: "text", text: "Describe what you see in 2-3 sentences." },
        ],
      },
    ],
  });
  return response.content[0].text;
}

async function describeFile(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  const mimeMap = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
  };
  const mediaType = mimeMap[ext] ?? "image/png";
  const data = fs.readFileSync(filePath).toString("base64");

  const response = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 512,
    messages: [
      {
        role: "user",
        content: [
          {
            type: "image",
            source: { type: "base64", media_type: mediaType, data },
          },
          { type: "text", text: "Describe what you see in 2-3 sentences." },
        ],
      },
    ],
  });
  return response.content[0].text;
}

const filePath = process.argv[2];
if (filePath) {
  console.log(`=== Describing local file: ${filePath} ===`);
  console.log(await describeFile(filePath));
} else {
  console.log("=== Describing image from URL ===");
  console.log(`URL: ${EXAMPLE_URL}\n`);
  console.log(await describeUrl(EXAMPLE_URL));
}
