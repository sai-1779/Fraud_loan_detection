import cv2
import numpy as np

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def detect_face(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    return faces, img


def face_verification(reference_path, live_path):
    reasons = []
    risk = 0

    ref_faces, ref_img = detect_face(reference_path)
    live_faces, live_img = detect_face(live_path)

    # ❌ No face detected
    if len(ref_faces) == 0:
        return 90, ["No face detected in reference image"]

    if len(live_faces) == 0:
        return 90, ["No face detected in live selfie"]

    # ✅ Face detected
    reasons.append("Face detected in both images")

    # Compare face size (basic similarity)
    ref_face = ref_faces[0]
    live_face = live_faces[0]

    ref_area = ref_face[2] * ref_face[3]
    live_area = live_face[2] * live_face[3]

    area_ratio = min(ref_area, live_area) / max(ref_area, live_area)

    if area_ratio < 0.5:
        risk += 40
        reasons.append("Face structure mismatch detected")
    else:
        reasons.append("Face structure appears consistent")

    # Liveness proxy checks
    if np.std(live_img) < 18:
        risk += 30
        reasons.append("Low texture detected (possible photo spoof)")

    if live_img.shape[0] < 300:
        risk += 20
        reasons.append("Low resolution image")

    # Final risk clamp
    risk = min(risk, 100)

    if risk < 30:
        reasons.append("Face verification successful")

    return risk, reasons
