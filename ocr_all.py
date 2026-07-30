import pytesseract
from PIL import Image
import os
import csv

SAMPLE_DIR = "data/sample"
OUTPUT_FILE = "data/ocr_results.csv"

rows = []
classes = sorted(os.listdir(SAMPLE_DIR))

for label in classes:
    folder = os.path.join(SAMPLE_DIR, label)
    if not os.path.isdir(folder):
        continue
    images = [f for f in os.listdir(folder) if f.endswith(".jpg")]
    print(f"Processing {label}: {len(images)} images")
    for img_name in images:
        img_path = os.path.join(folder, img_name)
        try:
            text = pytesseract.image_to_string(Image.open(img_path))
            text = text.replace("\n", " ").strip()
            rows.append({"filename": img_name, "label": label, "text": text})
        except Exception as e:
            print(f"  ERROR on {img_name}: {e}")

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["filename", "label", "text"])
    writer.writeheader()
    writer.writerows(rows)

print(f"\nDone. Extracted text from {len(rows)} documents.")
print(f"Saved to: {OUTPUT_FILE}")
