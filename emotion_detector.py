import cv2
from fer import FER
import requests
import time
import os

detector = FER(mtcnn=True)

# Tracks current visited page from a text file
PAGE_TRACK_FILE = "current_page.txt"

def read_current_page():
    if os.path.exists(PAGE_TRACK_FILE):
        with open(PAGE_TRACK_FILE, 'r') as f:
            return f.read().strip()
    return "unknown"

def start_emotion_monitor():
    print("[INFO] Initializing emotion detector...")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Could not access webcam.")
        return

    print("[INFO] Webcam opened successfully. Starting detection loop...")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        result = detector.detect_emotions(frame)
        if result:
            emotion, score = detector.top_emotion(frame)
            current_page = read_current_page()

            payload = {
                "page": current_page,
                "emotion": emotion,
                "confidence": round(score, 2)
            }

            try:
                requests.post("http://127.0.0.1:5000/log_emotion", json=payload)
                print(f"[DETECTED] {emotion} on {current_page} - Score: {score:.2f}")
            except Exception as e:
                print(f"[ERROR] Could not log emotion: {e}")

            time.sleep(5)  # Throttle to avoid spamming

        cv2.waitKey(1)

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_emotion_monitor()
