import cv2
import serial
import time
import numpy as np


arduino = serial.Serial('COM5', 9600, timeout=1)
time.sleep(2)

cap = cv2.VideoCapture(0)
frame_width = int(cap.get(3))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # --- Adjust for your color (e.g., red glove, object, etc.) ---
    lower_color = np.array([0, 120, 70])
    upper_color = np.array([10, 255, 255])

    mask = cv2.inRange(hsv, lower_color, upper_color)
    mask = cv2.GaussianBlur(mask, (7,7), 0)

    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        c = max(contours, key=cv2.contourArea)
        (x, y, w, h) = cv2.boundingRect(c)
        center_x = x + w//2

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)
        cv2.circle(frame, (center_x, y+h//2), 5, (255,0,0), -1)

        # Map position to servo angle
        angle = int((center_x / frame_width) * 180)
        arduino.write(f"{angle}\n".encode())
        cv2.putText(frame, f"Servo Angle: {angle}", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Gesture Servo Control", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
arduino.close()
cv2.destroyAllWindows()
