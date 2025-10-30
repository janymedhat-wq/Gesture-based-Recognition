import tensorflow as tf
import cv2
import serial
import numpy as np

arduino = serial.Serial('COM3', 9600)
model = tf.keras.models.load_model("gesture_model.h5")

cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    img = cv2.resize(frame, (224,224))
    pred = model.predict(np.expand_dims(img/255.0, axis=0))
    gesture = np.argmax(pred)

    servo_angle = int((gesture / (model.output_shape[-1]-1)) * 180)
    arduino.write(f"{servo_angle}\n".encode())
    cv2.putText(frame, f"Gesture: {gesture}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()