# Batches API

The Message Batches API processes large numbers of requests asynchronously at **50% off** normal pricing. Results are returned within 24 hours.

---

## When to Use It

- Processing thousands of documents
- Running evals on large datasets
- Bulk classification or extraction
- Any high-volume task where real-time response isn't needed

---

## Create a Batch

```python
import anthropic

client = anthropic.Anthropic()

# Build up to 10,000 requests per batch
requests = [
    {
        "custom_id": f"review-{i}",  # your unique ID per request
        "params": {
            "model": "claude-haiku-4-5-20251001",  # Haiku = cheapest for bulk
            "max_tokens": 256,
            "messages": [
                {
                    "role": "user",
                    "content": f"Classify as POSITIVE/NEGATIVE/NEUTRAL: '{reviews[i]}'"
                }
            ]
        }
    }
    for i in range(len(reviews))
]

batch = client.messages.batches.create(requests=requests)
print(f"Batch ID: {batch.id}")
print(f"Status:   {batch.processing_status}")  # "in_progress"
```

---

## Poll for Completion

```python
import time

def wait_for_batch(batch_id: str):
    while True:
        batch = client.messages.batches.retrieve(batch_id)
        print(f"Status: {batch.processing_status} | "
              f"Succeeded: {batch.request_counts.succeeded} | "
              f"Errored: {batch.request_counts.errored}")
        
        if batch.processing_status == "ended":
            return batch
        
        time.sleep(60)  # poll every minute

batch = wait_for_batch(batch.id)
```

---

## Retrieve Results

```python
results = {}

for result in client.messages.batches.results(batch.id):
    if result.result.type == "succeeded":
        text = result.result.message.content[0].text
        results[result.custom_id] = text
    elif result.result.type == "errored":
        results[result.custom_id] = f"ERROR: {result.result.error.error.message}"

# Access by your custom ID
print(results["review-0"])
```

---

## List and Cancel Batches

```python
# List all batches
for batch in client.messages.batches.list():
    print(batch.id, batch.processing_status, batch.created_at)

# Cancel a batch (only while in_progress)
client.messages.batches.cancel(batch_id)
```

---

## Full Working Example

```python
import anthropic
import time

client = anthropic.Anthropic()

# Sample dataset
texts = [
    "I love this product! Works perfectly.",
    "Terrible quality. Broke after one day.",
    "It's fine, nothing special.",
    "Best purchase I've made all year!",
    "Would not recommend to anyone.",
]

# Create batch
batch = client.messages.batches.create(
    requests=[
        {
            "custom_id": f"text-{i}",
            "params": {
                "model": "claude-haiku-4-5-20251001",
                "max_tokens": 10,
                "messages": [{"role": "user", "content": f"Sentiment (one word): {text}"}]
            }
        }
        for i, text in enumerate(texts)
    ]
)
print(f"Created batch: {batch.id}")

# Wait
while True:
    batch = client.messages.batches.retrieve(batch.id)
    if batch.processing_status == "ended":
        break
    print("Waiting...")
    time.sleep(30)

# Print results
for result in client.messages.batches.results(batch.id):
    idx = int(result.custom_id.split("-")[1])
    if result.result.type == "succeeded":
        sentiment = result.result.message.content[0].text.strip()
        print(f"{texts[idx][:40]:<40} → {sentiment}")
```

---

## Pricing Summary

| Mode | Cost |
|------|------|
| Synchronous API | 1× |
| Batches API | 0.5× (50% off) |

Batches also have no rate limit concerns — submit 10,000 requests at once.
