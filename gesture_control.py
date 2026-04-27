# gesture_control.py — STEP 5 FINAL
import cv2
import mediapipe as mp
import time
from emotion_engine import set_emotion
from kai_gui import set_talking

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# Emotion mapping
def apply_gesture_emotion(gesture):
    if gesture == "thumbs_up":
        set_emotion("professional")
    elif gesture == "open_palm":
        set_emotion("angry")
    elif gesture == "fist":
        set_emotion("cute")
    elif gesture == "peace":
        set_emotion("romantic")
    elif gesture == "wave":
        set_emotion("sweet")

# Detect gesture
def detect_gesture(hand_landmarks):
    lm = hand_landmarks.landmark

    # Thumb Up
    if lm[4].y < lm[3].y < lm[2].y:
        return "thumbs_up"

    # Fist → all fingers bent
    if all(lm[i].y > lm[i - 2].y for i in [8, 12, 16, 20]):
        return "fist"

    # Open palm → all fingers straight up
    if all(lm[i].y < lm[i - 2].y for i in [8, 12, 16, 20]):
        return "open_palm"

    # Peace sign
    if lm[8].y < lm[6].y and lm[12].y < lm[10].y:
        return "peace"

    return None

# Start camera and gesture scan
def start_gesture_mode():
    cap = cv2.VideoCapture(0)
    hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

    print("✨ Gesture Mode Active — move your hand in front of camera")

    last_gesture = None

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            for hand in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
                gesture = detect_gesture(hand)

                if gesture != last_gesture and gesture is not None:
                    print("Gesture detected:", gesture)
                    last_gesture = gesture

                    apply_gesture_emotion(gesture)
                    set_talking(False)

        cv2.putText(frame, "Press Q to Exit", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("KAI Gesture Control", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    set_emotion("idle")
    cap.release()
    cv2.destroyAllWindows()
