import cv2
import os
import time
import numpy as np
import threading
from playsound import playsound

# Face detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []
label_map = {}

label_id = 0

# Load criminal images
for file in os.listdir("criminals"):

    path = os.path.join("criminals", file)

    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)

    if img is None:
        continue

    detected = face_detector.detectMultiScale(img, 1.3, 5)

    for (x, y, w, h) in detected:

        face = img[y:y+h, x:x+w]

        # Resize for consistent training
        face = cv2.resize(face, (200, 200))

        faces.append(face)
        labels.append(label_id)

    label_map[label_id] = file
    label_id += 1

labels = np.array(labels)

trained = False

if len(faces) > 0:
    recognizer.train(faces, labels)
    trained = True


def play_alarm():
    threading.Thread(target=playsound, args=("alarm.mp3",), daemon=True).start()


def log_crime(name):

    with open("crime_log.txt", "a") as f:
        f.write(f"{name} detected at {time.ctime()}\n")


def start_detection():

    cam = cv2.VideoCapture(0)

    last_alarm = 0
    cooldown = 5

    while True:

        ret, frame = cam.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        detected = face_detector.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in detected:

            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

            face = gray[y:y+h, x:x+w]

            # Resize same as training
            face = cv2.resize(face, (200, 200))

            name = "Unknown"

            if trained:

                label, confidence = recognizer.predict(face)

                # Higher number = worse match
                if confidence < 80:

                    name = label_map[label]

                    current = time.time()

                    if current - last_alarm > cooldown:

                        filename = f"snapshots/{name}_{int(time.time())}.jpg"
                        cv2.imwrite(filename, frame)

                        play_alarm()

                        log_crime(name)

                        last_alarm = current

            cv2.putText(
                frame,
                name,
                (x,y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0,0,255),
                2
            )

        cv2.imshow("Crime Detection Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cam.release()
    cv2.destroyAllWindows()