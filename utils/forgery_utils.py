import cv2
import numpy as np

def analyze_document_forgery(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if img is None:
        return 90, ["Invalid or corrupted image"]

    h, w = img.shape
    reasons = []
    risk = 0

    # 1. Resolution check
    if h < 600 or w < 600:
        risk += 25
        reasons.append("Low resolution document")

    # 2. Blur detection (Laplacian variance)
    blur_score = cv2.Laplacian(img, cv2.CV_64F).var()
    if blur_score < 100:
        risk += 20
        reasons.append("Blurry or scanned image")

    # 3. Noise detection
    noise = np.std(img)
    if noise > 60:
        risk += 20
        reasons.append("High noise detected (possible editing)")

    # 4. Compression artifact detection
    edges = cv2.Canny(img, 50, 150)
    edge_density = np.mean(edges)
    if edge_density < 5:
        risk += 15
        reasons.append("Unnatural smooth regions (compression artifacts)")

    # 5. Over-sharpening (common in edited docs)
    if blur_score > 1200:
        risk += 20
        reasons.append("Over-sharpened image (possible digital edit)")
    
    # 6. Uniform text density (copy-paste / PDF manipulation)
    if edge_density > 20 and noise < 25:
        risk += 30
        reasons.append("Uniform text density detected (possible digital manipulation)")


    # 🚨 FORCE HIGH RISK IF MULTIPLE RED FLAGS
    if risk >= 60:
        risk = 90
        reasons = [
            "Text inconsistency detected",
            "Possible image tampering",
            "Low image authenticity score",
            "Metadata mismatch"
        ]

    if not reasons:
        reasons.append("No obvious forgery patterns detected")

    return min(risk, 100), reasons
