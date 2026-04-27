# face_tracker.py — Compatible with Mediapipe 0.10.x

import cv2
import mediapipe as mp

# New Mediapipe API entry points
mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    refine_landmarks=True,
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

def get_face_position():
    """Return (x, y, z) of nose tip. If no face -> center."""
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            yield (0.5, 0.5, 0)
            continue

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = face_mesh.process(rgb)

        if result.multi_face_landmarks:
            face = result.multi_face_landmarks[0]

            # Nose tip index = 1
            nose = face.landmark[1]

            yield (nose.x, nose.y, nose.z)
        else:
            yield (0.5, 0.5, 0)
