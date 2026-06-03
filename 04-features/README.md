# 04 — Features

Claude's API goes far beyond simple text chat. Pick the feature you need:

| Feature | File | One-liner |
|---------|------|-----------|
| Tool Use | [tool-use.md](./tool-use.md) | Give Claude functions it can call |
| Streaming | [streaming.md](./streaming.md) | Get tokens as they are generated |
| Vision | [vision.md](./vision.md) | Send images alongside text |
| Files API | [files-api.md](./files-api.md) | Upload reusable files by reference |
| Citations | [citations.md](./citations.md) | Ground answers in source documents |
| Prompt Caching | [prompt-caching.md](./prompt-caching.md) | Cache repeated context to save cost/latency |

---

## Which Feature for Which Job?

```
Need Claude to take real-world actions?       → Tool Use
Want low-latency / progressive UI?           → Streaming
Analyzing images, screenshots, PDFs?         → Vision
Reusing the same big document across calls?  → Files API + Prompt Caching
Need sourced, verifiable answers?            → Citations
Processing large docs repeatedly?            → Prompt Caching
```
