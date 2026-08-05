import json
import os
from collections import defaultdict

INPUT_FILE = "data/extracted_text/ocr_results.json"
OUTPUT_FILE = "data/extracted_text/chunked_ocr.json"


def chunk_text(text, chunk_size=250, overlap=50):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        chunk = words[start:start + chunk_size]

        chunks.append(
            " ".join(chunk)
        )

        start += chunk_size - overlap

    return chunks


# ==========================
# LOAD OCR DATA
# ==========================

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    ocr_data = json.load(f)

# ==========================
# MERGE BY PAGE
# ==========================

page_texts = defaultdict(list)

for item in ocr_data:

    page = item["page"]

    page_texts[page].append(
        item["text"]
    )

# ==========================
# CREATE CHUNKS
# ==========================

chunked_data = []

for page in sorted(page_texts.keys()):

    full_page_text = " ".join(
        page_texts[page]
    )

    chunks = chunk_text(
        full_page_text,
        chunk_size=250,
        overlap=50
    )

    for chunk_id, chunk in enumerate(chunks):

        chunked_data.append({
            "page": page,
            "chunk_id": chunk_id,
            "text": chunk
        })

# ==========================
# SAVE
# ==========================

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        chunked_data,
        f,
        indent=4,
        ensure_ascii=False
    )

print(
    f"Saved {len(chunked_data)} chunks to {OUTPUT_FILE}"
)
