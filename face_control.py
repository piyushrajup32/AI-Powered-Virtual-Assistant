# face_control.py — STEP 6 FINAL (Face Tracking, Smile, Blink, Eye Contact)
import cv2
import mediapipe as mp
import time
import numpy as np

from emotion_engine import set_emotion
from kai_gui import set_talking

mp_face = mp.solutions.face_mesh

# Thresholds
BLINK_THRESHOLD = 4.5
SMILE_THRESHOLD = 0.35
FACE_LOST_TIMEOUT = 2

def distance(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))

def start_face_mode():
    cap = cv2.VideoCapture(0)
    face_mesh = mp_face.FaceMesh(min_detection_confidence=0.6,
                                 min_tracking_confidence=0.6)

    last_seen = time.time()
    blink_last = False

    print("✨ Face Tracking Mode Active")

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = face_mesh.process(rgb)

        if result.multi_face_landmarks:
            last_seen = time.time()

            for face in result.multi_face_landmarks:
                landmarks = face.landmark

                # Extract points
                left_eye_top = (landmarks[159].x * w, landmarks[159].y * h)
                left_eye_bottom = (landmarks[145].x * w, landmarks[145].y * h)
                right_eye_top = (landmarks[386].x * w, landmarks[386].y * h)
                right_eye_bottom = (landmarks[374].x * w, landmarks[374].y * h)

                # Eye distances
                left_eye_dist = distance(left_eye_top, left_eye_bottom)
                right_eye_dist = distance(right_eye_top, right_eye_bottom)

                # Blink detection
                if left_eye_dist < BLINK_THRESHOLD and right_eye_dist < BLINK_THRESHOLD:
                    if not blink_last:
                        set_emotion("romantic")
                        set_talking(False)
                        print("Blink detected ❤️")
                    blink_last = True
                else:
                    blink_last = False

                # Smile detection
                left_mouth = (landmarks[61].x * w, landmarks[61].y * h)
                right_mouth = (landmarks[291].x * w, landmarks[291].y * h)
                top_mouth = (landmarks[13].x * w, landmarks[13].y * h)
                bottom_mouth = (landmarks[14].x * w, landmarks[14].y * h)

                mouth_width = distance(left_mouth, right_mouth)
                mouth_height = distance(top_mouth, bottom_mouth)

                smile_ratio = mouth_height / mouth_width

                if smile_ratio > SMILE_THRESHOLD:
                    print("Smile detected 😊")
                    set_emotion("cute")
                    set_talking(False)

                # Head tilt
                nose_tip = landmarks[1].x * w
                face_center = landmarks[9].x * w

                if nose_tip - face_center > 20:
                    print("Head tilt right ➡️")
                    set_emotion("sweet")

                elif nose_tip - face_center < -20:
                    print("Head tilt left ⬅️")
                    set_emotion("sweet")

        else:
            # If face is not detected for a while
            if time.time() - last_seen > FACE_LOST_TIMEOUT:
                print("Face lost 😢")
                set_emotion("angry")
                set_talking(False)

        cv2.putText(frame, "Press Q to Exit", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("KAI Face Tracking", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    face_mesh.close()
    cap.release()
    cv2.destroyAllWindows()
    set_emotion("idle")
