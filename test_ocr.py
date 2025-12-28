from utils import ocr_utils
from PIL import Image
import pytesseract

print("Tesseract path:", pytesseract.pytesseract.tesseract_cmd)

img = Image.new("RGB", (200, 100), color="white")
text = pytesseract.image_to_string(img)

print("OCR OUTPUT:", text)
print("OCR WORKING SUCCESSFULLY")
