This project implements a gesture-controlled servo motor system integrating computer vision, deep learning, and embedded control. The system captures real-time video input through a webcam, classifies hand gestures using a TensorFlow-based convolutional neural network (CNN), and transmits control commands to an Arduino microcontroller to actuate a servo motor.

The pipeline consists of three primary modules:

Data Acquisition – Gesture images are collected using OpenCV and stored for training.

Model Training – A transfer learning approach is applied using MobileNetV2 as a feature extractor, fine-tuned for gesture recognition.

Real-Time Inference and Control – The trained model performs live gesture classification, converting predictions into servo rotation angles via serial communication.

This integration demonstrates a compact AI-to-hardware control loop, bridging computer vision and robotics through low-latency communication and efficient model deployment. The architecture is designed for expandability — additional gestures, hardware peripherals, or lightweight model versions (e.g., TensorFlow Lite) can be incorporated with minimal modification.
