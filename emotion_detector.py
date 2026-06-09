import cv2
from deepface import DeepFace

def detect_emotion():
    cap = cv2.VideoCapture(0)
    detected_emotion = "neutral"

    print("Looking at your face... hold still!")

    ret, frame = cap.read()

    if ret:
        try:
            result = DeepFace.analyze(
                frame,
                actions=['emotion'],
                enforce_detection=False
            )
            detected_emotion = result[0]['dominant_emotion']
            print(f"I detected: {detected_emotion}")

        except Exception as e:
            print(f"Could not detect face: {e}")

    cap.release()
    return detected_emotion