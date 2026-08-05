import json
import os

INPUT_FILE = "data/extracted_text/ocr_results.json"
OUTPUT_FILE = "data/validated_text/validated_results.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    records = json.load(f)

validated_records = []

for record in records:

    print("\n" + "=" * 60)
    print(f"Page: {record['page']}")
    print(f"Box : {record['box']}")
    print("-" * 60)

    print("OCR Text:")
    print(record["text"])

    print("\nPress Enter to keep text")
    print("OR type corrected text")

    corrected_text = input("Correction: ").strip()

    if corrected_text:
        record["text"] = corrected_text

    validated_records.append(record)

os.makedirs(
    os.path.dirname(OUTPUT_FILE),
    exist_ok=True
)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(
        validated_records,
        f,
        indent=4,
        ensure_ascii=False
    )

print("\nValidation completed.")
print(f"Saved to: {OUTPUT_FILE}")