"""04 — Vision: send images to Claude.

Usage:
    python 04_vision.py                  # uses a public URL example
    python 04_vision.py path/to/img.png  # uses a local file
"""
import anthropic
import base64
import sys
from pathlib import Path

client = anthropic.Anthropic()

EXAMPLE_IMAGE_URL = (
    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/"
    "PNG_transparency_demonstration_1.png/280px-PNG_transparency_demonstration_1.png"
)


def describe_image_url(url: str) -> str:
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "image", "source": {"type": "url", "url": url}},
                    {"type": "text", "text": "Describe what you see in this image in 2-3 sentences."},
                ],
            }
        ],
    )
    return response.content[0].text


def describe_image_file(path: str) -> str:
    p = Path(path)
    suffix = p.suffix.lower()
    mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".png": "image/png", ".gif": "image/gif",
            ".webp": "image/webp"}.get(suffix, "image/png")
    data = base64.standard_b64encode(p.read_bytes()).decode()

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {"type": "base64", "media_type": mime, "data": data},
                    },
                    {"type": "text", "text": "Describe what you see in this image in 2-3 sentences."},
                ],
            }
        ],
    )
    return response.content[0].text


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
        print(f"=== Describing local file: {path} ===")
        print(describe_image_file(path))
    else:
        print(f"=== Describing image from URL ===")
        print(f"URL: {EXAMPLE_IMAGE_URL}\n")
        print(describe_image_url(EXAMPLE_IMAGE_URL))
