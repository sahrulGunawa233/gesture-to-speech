import cv2
import mediapipe as mp
import threading
from collections import deque
from modules.gesture import detect_gesture, draw_landmarks, gesture_dict
from modules.tts import speak

mp_hands = mp.solutions.hands

# Fungsi jalan di thread terpisah
def speak_async(text):
    t = threading.Thread(target=speak, args=(text,))
    t.daemon = True
    t.start()

def main():
    cap = cv2.VideoCapture(0)

    # Resolusi lebih rendah biar fps tinggi
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    with mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.85,   # lebih tinggi
        min_tracking_confidence=0.85
    ) as hands:
        last_gesture = None
        gesture_buffer = deque(maxlen=5)  # simpan 5 frame terakhir

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            result = hands.process(rgb)

            if result.multi_hand_landmarks:
                for hand_landmarks in result.multi_hand_landmarks:
                    draw_landmarks(frame, hand_landmarks)
                    gesture = detect_gesture(hand_landmarks)
                    gesture_buffer.append(gesture)

                    # Gesture valid jika sama 3x berturut-turut
                    if (
                        gesture is not None
                        and gesture_buffer.count(gesture) >= 3
                        and gesture != last_gesture
                    ):
                        last_gesture = gesture
                        text = gesture_dict.get(gesture, "")
                        if text:
                            print(f"[INFO] Gesture: {gesture} → {text}")
                            speak_async(text)

            cv2.imshow("Gesture to Speech", frame)

            if cv2.waitKey(1) & 0xFF == 27:  # ESC keluar
                break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
