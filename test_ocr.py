import pytesseract
from PIL import Image

# Connect to Tesseract (IMPORTANT)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img = Image.open("test.png")  # make sure this file exists

# Extract text
text = pytesseract.image_to_string(img)

print("Extracted Text:\n")
print(text)