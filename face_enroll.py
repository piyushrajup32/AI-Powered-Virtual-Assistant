# face_enroll.py — Capture your face & save for DeepFace authentication
import cv2

def enroll_face():
    cam = cv2.VideoCapture(0)
    print("📸 Sit still — capturing face...")
    
    while True:
        ret, frame = cam.read()
        if not ret:
            print("Camera error!")
            break

        cv2.imshow("Face Enrollment - Press S to Save", frame)

        if cv2.waitKey(1) & 0xFF == ord('s'):
            cv2.imwrite("owner_face.jpg", frame)
            print("✅ Face saved as owner_face.jpg")
            break
    
    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    enroll_face()
