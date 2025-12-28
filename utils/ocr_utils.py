import pytesseract
from PIL import Image
import os

# 🔴 IMPORTANT: SET TESSERACT PATH (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(img_path):
    if not os.path.exists(img_path):
        return ""

    img = Image.open(img_path)
    text = pytesseract.image_to_string(img)
    return text.strip()
