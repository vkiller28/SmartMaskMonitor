import cv2
import numpy as np
from tensorflow.keras.models import load_model
from database.logger import log_detection

# Paths
FACE_CASCADE_PATH = "../models/haarcascade_frontalface_default.xml"
MASK_MODEL_PATH = "../models/mask_detection.h5"

# Load models
face_cascade = cv2.CascadeClassifier(FACE_CASCADE_PATH)
mask_model = load_model(MASK_MODEL_PATH)

# Labels & colors
LABELS = ["No Mask", "Mask"]
COLORS = [(0, 0, 255), (0, 255, 0)]  # Red, Green
# Log each detection
log_detection(label, float(confidence))

# Start webcam
cap = cv2.VideoCapture(0)

print("✅ Realtime Mask Detection Started")
print("👉 Press 'Q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]

        if face.size == 0:
            continue

        face = cv2.resize(face, (128, 128))
        face = face.astype("float32") / 255.0
        face = np.expand_dims(face, axis=0)

        pred = mask_model.predict(face, verbose=0)[0]
        label_idx = np.argmax(pred)
        label = LABELS[label_idx]
        confidence = pred[label_idx] * 100

        # Log detection to database
        log_detection(label, float(confidence))

        color = COLORS[label_idx]
        text = f"{label}: {confidence:.2f}%"
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(
            frame,
            text,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )

    cv2.imshow("Smart Access Control - Mask Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
