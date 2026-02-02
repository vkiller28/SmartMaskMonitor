import cv2
from tensorflow.keras.models import load_model
import numpy as np
from database.logger import log_detection
import time

# Load models
face_cascade = cv2.CascadeClassifier("models/haarcascade_frontalface_default.xml")
mask_model = load_model("models/mask_detection.h5")

last_log_time = 0  # prevent spam logging

def generate_frames():
    global last_log_time
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        for (x, y, w, h) in faces:
            face = frame[y:y+h, x:x+w]
            face_resized = cv2.resize(face, (128, 128))
            face_input = np.expand_dims(face_resized/255.0, axis=0)

            pred = mask_model.predict(face_input, verbose=0)[0]

            confidence = float(np.max(pred) * 100)
            label = "Mask" if pred[0] > 0.5 else "No Mask"
            color = (0,255,0) if label=="Mask" else (0,0,255)

            # ✅ Log every 3 seconds only
            if time.time() - last_log_time > 3:
                log_detection(label, confidence)
                last_log_time = time.time()

            cv2.rectangle(frame,(x,y),(x+w,y+h),color,2)
            cv2.putText(frame,
                        f"{label} {confidence:.1f}%",
                        (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9,
                        color,2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
