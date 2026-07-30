# ocr_test.py — extract text from a single scanned document
import pytesseract
from PIL import Image
import os

folder = "data/sample/Letter"
first_image = os.listdir(folder)[0]
image_path = os.path.join(folder, first_image)

print(f"Reading: {image_path}\n")

image = Image.open(image_path)
text = pytesseract.image_to_string(image)

print("----- EXTRACTED TEXT -----")
print(text)
print("----- END -----")
