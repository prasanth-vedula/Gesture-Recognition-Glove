# 🧤 TinyML Gesture Recognition Glove

A complete Embedded AI (TinyML) project that recognizes hand gestures using IMU sensor data and a TensorFlow Lite neural network optimized for deployment on microcontrollers.

---

# Project Overview

This project demonstrates the complete TinyML development pipeline:

Sensor Data
↓

Dataset Generation

↓

Neural Network Training

↓

Model Evaluation

↓

TensorFlow Lite Conversion

↓

INT8 Quantization

↓

Embedded Firmware Integration

↓

Real-Time Gesture Recognition Dashboard

The project is designed as a simulation-first implementation that can later be deployed on embedded hardware such as STM32, ESP32, or Arduino Nano 33 BLE Sense.

---

# Objectives

- Develop an AI-based gesture recognition system.
- Simulate MPU6050 accelerometer and gyroscope data.
- Train a lightweight neural network.
- Convert the trained model into TensorFlow Lite format.
- Optimize the model for embedded deployment.
- Integrate the model into embedded firmware.
- Visualize predictions through a desktop dashboard.

---

# Supported Gestures

| Gesture | Description |
|---------|-------------|
| Wave Left | Hand moved left |
| Wave Right | Hand moved right |
| Circle | Circular hand motion |
| Shake | Rapid shaking motion |
| Double Tap | Double tapping gesture |

---

# Technologies Used

## Programming

- Python 3.11
- C++
- Arduino Framework

## Artificial Intelligence

- TensorFlow
- TensorFlow Lite
- TensorFlow Lite Micro

## Machine Learning

- Scikit-learn
- NumPy
- Pandas

## Visualization

- Matplotlib
- Tkinter

## Embedded Systems

- MPU6050 IMU
- I2C Communication
- TinyML
---

# System Architecture

```
                  +----------------------+
                  |  Gesture Simulator   |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | gesture_dataset.csv  |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | Neural Network Train |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | Keras AI Model       |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | TensorFlow Lite      |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | INT8 Quantization    |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | model_data.h         |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | Embedded Firmware    |
                  +----------+-----------+
                             |
                             v
                  +----------------------+
                  | TinyML Dashboard     |
                  +----------------------+
```

---

# Folder Structure

```
gesture-recognition-glove(project-2)
│
├── dataset/
├── demo/
├── documentation/
├── firmware/
├── model/
├── screenshots/
├── tools/
├── training/
├── visualization/
├── README.md
└── requirements.txt
```

---

# Features

✔ TinyML Gesture Recognition

✔ TensorFlow Neural Network

✔ TensorFlow Lite Conversion

✔ INT8 Model Quantization

✔ Embedded Firmware

✔ MPU6050 Sensor Interface

✔ Real-Time Dashboard

✔ AI Model Evaluation

✔ Confusion Matrix

✔ Accuracy & Loss Graphs

✔ StandardScaler Normalization

✔ Label Encoding

✔ Modular Project Structure

✔ Simulation-Based Development

✔ Deployment-Ready Firmware

---

# Machine Learning Pipeline

1. Generate IMU sensor data.

2. Store data as CSV.

3. Preprocess dataset.

4. Encode gesture labels.

5. Normalize sensor values.

6. Train neural network.

7. Evaluate accuracy.

8. Convert to TensorFlow Lite.

9. Quantize model.

10. Embed model into firmware.

11. Perform real-time inference.
---

# Installation

## Clone Repository

```bash
git clone https://github.com/prasanth-vedula/gesture-recognition-glove.git
```

---

## Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## Generate Dataset

```bash
cd training

python collect_data.py
```

---

## Train AI Model

```bash
python train_gesture_cnn.py
```

---

## Evaluate Model

```bash
python evaluate_model.py
```

---

## Convert TensorFlow Lite Model

```bash
python convert_to_tflite.py
```

---

## Generate INT8 Model

```bash
python quantize_model.py
```

---

## Generate model_data.h

```bash
cd tools

python generate_model_header.py
```

---

## Launch Dashboard

```bash
cd visualization

python realtime_plot.py
```

---

# AI Model Summary

| Property | Value |
|-----------|-------|
| Model Type | Feed Forward Neural Network |
| Input Features | 6 |
| Hidden Layer 1 | 64 Neurons |
| Hidden Layer 2 | 32 Neurons |
| Output Classes | 5 |
| Activation | ReLU |
| Output Activation | Softmax |
| Optimizer | Adam |
| Loss Function | Categorical Crossentropy |

---

# Performance

| Metric | Result |
|---------|--------|
| Training Accuracy | 99.87% |
| Validation Accuracy | 99.00% |
| Test Accuracy | 99.50% |
| Number of Gestures | 5 |
| Dataset Samples | 1000 |

---

# Screenshots

The project includes:

- Dataset Generation
- Training Accuracy Graph
- Loss Graph
- Confusion Matrix
- TinyML Dashboard
- Firmware Structure

Screenshots are available inside the **screenshots/** directory.

---

# Embedded Deployment

The trained TensorFlow model is converted into:

- TensorFlow Lite (.tflite)
- INT8 Quantized Model
- Embedded Header File (model_data.h)

This enables deployment on low-memory microcontrollers.

---

# Current Status

✔ Dataset Generation Completed

✔ AI Model Training Completed

✔ Model Evaluation Completed

✔ TensorFlow Lite Conversion Completed

✔ INT8 Quantization Completed

✔ Embedded Firmware Completed

✔ Dashboard Visualization Completed

✔ Simulation Successfully Verified

---

# Future Improvements

- Real MPU6050 Sensor Integration
- Live Gesture Prediction
- BLE Communication
- OLED Display
- FreeRTOS Support
- Edge AI Optimization
- Power Consumption Optimization
- On-device Continuous Learning

---

# Skills Demonstrated

- Embedded Systems

- TinyML

- TensorFlow Lite

- Machine Learning

- Neural Networks

- Sensor Data Processing

- Embedded C

- Python

- Data Visualization

- Firmware Development

- AI Model Optimization

- Model Quantization

---

# License

This project is developed for educational and portfolio purposes.

---

# Author

**Vedula China Venkata Prasanth**

Electronics and Communication Engineering

Embedded Systems | TinyML | AI | IoT

GitHub:
(https://github.com/prasanth-vedula)

LinkedIn:
(www.linkedin.com/in/prasanth-vedula-84a96927a)