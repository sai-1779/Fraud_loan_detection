import pytesseract
from PIL import Image
import re

def extract_text_from_image(path):
    try:
        img = Image.open(path)
        text = pytesseract.image_to_string(img, lang='eng')
        return text
    except Exception as e:
        return str(e)
