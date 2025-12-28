import cv2
import time
import numpy as np
import os

def verify_face_and_liveness():
    os.makedirs("static/selfies", exist_ok=True)

    cap = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    blink_detected = False
    head_moved = False
    prev_x = None
    capture_done = False

    start_time = time.time()
    instruction = "Blink your eyes"

    saved_path = ""

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

            face_roi = gray[y:y+h, x:x+w]

            # ---------- BLINK DETECTION (variance proxy) ----------
            if np.std(face_roi) > 20:
                blink_detected = True
                instruction = "Turn your head LEFT or RIGHT"

            # ---------- HEAD MOVEMENT ----------
            face_center_x = x + w // 2
            if prev_x is not None and abs(face_center_x - prev_x) > 35:
                head_moved = True

            prev_x = face_center_x

            # ---------- CAPTURE SELFIE ----------
            if blink_detected and head_moved and not capture_done:
                filename = f"selfie_{int(time.time())}.jpg"
                saved_path = f"static/selfies/{filename}"
                cv2.imwrite(saved_path, frame)
                capture_done = True
                break

        # ---------- UI TEXT ----------
        cv2.putText(
            frame,
            instruction,
            (30, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        cv2.imshow("Face Match & Liveness (Press Q to cancel)", frame)

        if capture_done:
            break

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        if time.time() - start_time > 15:
            break

    cap.release()
    cv2.destroyAllWindows()

    # ---------- RISK CALCULATION ----------
    risk = 0
    reasons = []

    if not blink_detected:
        risk += 40
        reasons.append("No blink detected")

    if not head_moved:
        risk += 40
        reasons.append("No head movement detected")

    if not saved_path:
        risk += 20
        reasons.append("Selfie not captured")

    if risk == 0:
        reasons.append("Live face verified successfully")

    return min(risk, 100), reasons, saved_path
