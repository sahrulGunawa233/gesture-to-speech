import mediapipe as mp

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# Mapping gesture -> teks
gesture_dict = {
    "open_hand": "Halo semuanya!",
    "thumbs_up": "Bagus sekali!",
    "victory": "Selamat!",
    "fist": "Nama saya Sahrul Gunawan",
    "bye": "Sampai jumpa",
    "rock": "Apa kabar?"   # 👌 gesture baru
}

def draw_landmarks(frame, hand_landmarks):
    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

def finger_status(hand_landmarks):
    fingers = []
    tips = [4, 8, 12, 16, 20]
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x:
        fingers.insert(0, 1)
    else:
        fingers.insert(0, 0)
    return fingers

def detect_gesture(hand_landmarks):
    fingers = finger_status(hand_landmarks)

    if fingers == [1,1,1,1,1]:
        return "open_hand"
    elif fingers == [1,0,0,0,0]:
        return "thumbs_up"
    elif fingers == [0,1,1,0,0]:
        return "victory"
    elif fingers == [0,0,0,0,0]:
        return "fist"
    elif fingers == [0,1,0,0,0]:  # telunjuk saja
        return "bye"
    elif fingers == [0,1,0,0,1]:  # telunjuk + kelingking
        return "rock"
    return None
