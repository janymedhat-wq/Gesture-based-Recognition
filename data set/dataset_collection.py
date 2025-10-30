import cv2
import os
import numpy as np

cap = cv2.VideoCapture(0)
gesture_name = input("Enter gesture label name: ")
os.makedirs(f"dataset/{gesture_name}", exist_ok=True)

count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow("Frame", frame)
    key = cv2.waitKey(1)
    if key == ord("c"):
        cv2.imwrite(f"dataset/{gesture_name}/{count}.jpg", frame)
        print(f"Captured {count}")
        count += 1
    elif key == 27:
        break
cap.release()
cv2.destroyAllWindows()