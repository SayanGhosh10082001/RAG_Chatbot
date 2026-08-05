import os
import json
import easyocr
import re

INPUT_FOLDER = "data/cropped_boxes"
OUTPUT_FOLDER = "data/extracted_text"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

reader = easyocr.Reader(['en'])

results = []

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)   # remove extra spaces
    return text.strip()

for image_file in os.listdir(INPUT_FOLDER):

    if not image_file.endswith(".png"):
        continue

    image_path = os.path.join(INPUT_FOLDER, image_file)

    print(f"Processing: {image_file}")

    ocr_result = reader.readtext(image_path)

    extracted_text = " ".join([item[1] for item in ocr_result])
    extracted_text = clean_text(extracted_text)

    parts = image_file.replace(".png", "").split("_")

    record = {
        "page": int(parts[1]),   
        "box": int(parts[3]),    
        "file": image_file,
        "text": extracted_text
    }

    results.append(record)

# Save OCR results
output_file = os.path.join(OUTPUT_FOLDER, "ocr_results.json")

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

print(f"\nSaved OCR results to {output_file}")