# 🤖 Gesture-Based Servo Control (TensorFlow + Arduino + OpenCV)

This project allows you to **control a servo motor using hand gestures** captured via a webcam.  
It combines **computer vision (OpenCV)**, **deep learning (TensorFlow)**, and **Arduino hardware control**.

---

## 🧠 Overview

The system works in three stages:
1. **Dataset Collection** – Capture gesture images using your webcam.
2. **Model Training** – Train a deep learning model (MobileNetV2) to recognize gestures.
3. **Real-Time Inference + Control** – Use the trained model to control a servo motor via Arduino.

---

## 🧩 Features

- Real-time gesture detection with a trained CNN.
- Servo control using serial communication (Python ↔ Arduino).
- Modular pipeline for dataset creation, training, and inference.
- TensorFlow-based transfer learning using MobileNetV2.

---

## 🗂️ Project Structure

```
gesture_servo_project/
│
├── dataset_collection.py   # Capture gesture images
├── train_model.py          # Train a CNN on gesture dataset
├── inference_control.py    # Run real-time gesture inference and control Arduino
├── arduino_servo.ino       # Arduino code to rotate servo
└── README.md               # Project documentation
```

---

## ⚙️ Requirements

### 🧠 Python Dependencies
Install the following:
```bash
pip install tensorflow opencv-python numpy
```

### ⚡ Hardware Requirements
- Arduino UNO (or compatible)
- Servo motor (SG90 recommended)
- Jumper wires
- USB cable

---

## 🔌 Circuit Diagram

| Arduino Pin | Component | Description       |
|--------------|------------|-------------------|
| 5V           | Servo VCC | Power supply      |
| GND          | Servo GND | Ground connection |
| 9            | Servo Signal | PWM control pin  |

---

## 🚀 How to Run

### 1. Collect Gesture Data
Run:
```bash
python dataset_collection.py
```
Press **‘c’** to capture frames and **Esc** to stop.

---

### 2. Train the Model
```bash
python train_model.py
```
This creates and saves a model named `gesture_model.h5`.

---

### 3. Upload Arduino Code
Upload `arduino_servo.ino` to your Arduino using the Arduino IDE.

---

### 4. Run Inference
```bash
python inference_control.py
```
The script:
- Opens your webcam.
- Recognizes gestures.
- Sends servo angles (0–180°) to Arduino via serial.

---

## 🧠 Model Details

- **Base model:** MobileNetV2 (pre-trained on ImageNet)
- **Input size:** 224x224x3
- **Output:** Softmax layer (number of gesture classes)
- **Training epochs:** 10 (customizable)

---

## 🧰 Notes

- You can add more gestures by creating new folders under `dataset/`.
- Tune servo pin and COM port as needed in `arduino_servo.ino` and `inference_control.py`.
- For faster inference, you can export the model to TensorFlow Lite.

---

## 🧑‍💻 Author
**Medhat Ullah**  
Passionate about AI, robotics, and mechatronics.  
🌐 [GitHub](https://github.com/) • 🚀 [Portfolio Coming Soon]

---

## 🪐 License
This project is open-source under the **MIT License**.
