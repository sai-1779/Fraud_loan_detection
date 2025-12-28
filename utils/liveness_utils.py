import cv2
import time
import numpy as np

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def run_liveness_check():
    cap = cv2.VideoCapture(0)
    start_time = time.time()

    blink_detected = False
    head_moved = False
    prev_x = None

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            frame_count += 1

            # Draw face box
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

            # Head movement detection
            face_center_x = x + w // 2
            if prev_x is not None:
                if abs(face_center_x - prev_x) > 35:
                    head_moved = True
            prev_x = face_center_x

            # Blink proxy (brightness variation)
            face_roi = gray[y:y+h, x:x+w]
            if np.std(face_roi) > 22:
                blink_detected = True

        cv2.putText(
            frame,
            "Blink OR Move Head",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (255, 0, 0),
            2
        )

        cv2.imshow("Liveness Check (Press Q)", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        if time.time() - start_time > 10:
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

    if frame_count < 15:
        risk += 20
        reasons.append("Insufficient face frames detected")

    if risk == 0:
        reasons.append("Live user confirmed")

    return min(risk, 100), reasons
