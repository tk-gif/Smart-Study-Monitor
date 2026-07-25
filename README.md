# 📚 Smart Study Monitor

An AI-powered study companion that helps students stay focused by tracking study sessions, detecting phone usage in real-time, and logging productivity statistics using Computer Vision.

---

## 📖 Overview

Smart Study Monitor is a real-time computer vision application developed using Python, OpenCV, and Ultralytics YOLOv8. The system monitors a student's study session through a webcam, keeps track of study duration, detects mobile phone usage, and automatically logs study sessions for later analysis.

The project aims to encourage distraction-free study sessions while demonstrating the practical use of Artificial Intelligence and Computer Vision in productivity applications.

---

## ✨ Features

- 🎥 Real-time webcam monitoring
- ⏱ Live study timer
- 📱 AI-powered phone detection using YOLOv8
- 📊 Professional dashboard interface
- 💾 Automatic study session logging (CSV)
- 🖥 Clean modular architecture
- ⚡ Real-time object detection

---

## 🛠 Tech Stack

### Languages
- Python

### Libraries
- OpenCV
- Ultralytics YOLOv8
- CSV
- Time
- Datetime

### AI Model
- YOLOv8 (Ultralytics)

---

## 📂 Project Structure

```
smart-study-monitor/
│
├── main.py                 # Main application
├── timer.py                # Study timer
├── phone_detector.py       # YOLO phone detection
├── session_logger.py       # Session logging
├── ui.py                   # Dashboard UI
├── study_sessions.csv      # Logged study sessions
├── requirements.txt
├── README.md
└── yolov8s.pt
```

## 📊 How It Works

1. Opens the webcam.
2. Starts a study timer.
3. Continuously detects mobile phones using YOLOv8.
4. Displays live information on the dashboard.
5. Saves study session information into a CSV file.

---

## 📁 Session Log Example

```
Date,Duration (seconds)

2026-07-25 18:42:10,1245
2026-07-25 20:15:54,3618
```

---

## 📸 Dashboard

Displays

- Study Timer
- Phone Detection Status
- Session Status
- Live Webcam Feed

---

## 🚀 Future Improvements

- 📈 Daily productivity graphs
- 🍅 Pomodoro mode
- 📵 Phone distraction counter
- 😊 Face detection
- 👀 Eye tracking
- 😴 Drowsiness detection
- 📅 Study streak tracking
- 📊 Weekly analytics dashboard
- ☁ Cloud database integration

---

## ⚠️ Current Limitations

The application uses the pretrained YOLOv8 model trained on the COCO dataset.

Because of this, visually similar objects such as calculators or TV remotes may occasionally be detected as mobile phones. This is a limitation of the pretrained model rather than the application's implementation.

Future versions may improve this by training a custom object detection model specifically for educational environments.

---

## 🎯 Learning Outcomes

This project demonstrates practical experience with:

- Artificial Intelligence
- Computer Vision
- Object Detection
- Real-Time Video Processing
- Python Development
- OpenCV
- Modular Software Design
- Data Logging
- Git & GitHub Version Control

---

## Project By !

**Taral Kambarkar**

Engineering Student | Artificial Intelligence & Machine Learning

GitHub: https://github.com/tk-gif
linked In: https://www.linkedin.com/in/taral-kambarkar-1295b635a/
