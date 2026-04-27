# face_login.py — DeepFace based Face Unlock for KAI
from deepface import DeepFace
import cv2
import time

def face_unlock():
    cam = cv2.VideoCapture(0)
    print("🔍 Authenticating face...")

    start = time.time()

    while True:
        ret, frame = cam.read()
        if not ret:
            print("Camera error!")
            break

        try:
            result = DeepFace.verify(img1_path="owner_face.jpg", img2_path=frame, enforce_detection=False)

            if result["verified"]:
                print("✅ Face Verified — Access Granted!")
                cam.release()
                cv2.destroyAllWindows()
                return True

        except Exception as e:
            print("Detection Error:", e)

        # 10-second timeout
        if time.time() - start > 10:
            print("❌ Face not verified — Access Denied")
            break

        cv2.imshow("Face Login", frame)

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()
    return False

if __name__ == "__main__":
    face_unlock()
