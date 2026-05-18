# Face Emotion Recognition System

A real-time face emotion recognition web application built using **Django**, **OpenCV**, and **Deep Learning** technologies.  
This system detects human facial expressions through a webcam and classifies emotions automatically in real time.

---

## Project Overview

The purpose of this project is to implement a computer vision and deep learning system capable of recognizing facial emotions from live camera input. The application processes video frames, detects faces, and predicts emotional states using a trained AI model.

The system is designed as a web-based application to provide an interactive and accessible user experience.

---

## Features

- Real-time face detection
- Real-time emotion recognition
- Webcam integration
- Deep learning-based prediction
- Web interface using Django
- Live prediction visualization
- Responsive and lightweight system

---

## Detected Emotions

The model is capable of recognizing the following emotions:

- Happy
- Sad
- Angry
- Neutral
- Fear
- Surprise
- Disgust

---

## Technologies Used

| Technology | Description |
|---|---|
| Python | Main programming language |
| Django | Web framework |
| OpenCV | Face detection and image processing |
| TensorFlow / Keras | Deep learning framework |
| NumPy | Numerical computation |
| HTML/CSS/JavaScript | Frontend interface |

---

## Project Structure

```bash
face-emotion-recognition/
│
├── emotion_model/
├── static/
├── templates/
├── media/
├── dataset/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation Guide

### 1. Clone Repository

```bash
git clone https://github.com/Hoomanie/realtime-face-emotion-recognition.git
cd realtime-face-emotion-recognition
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the Server

```bash
python manage.py runserver
```

---

### 5. Open in Browser

```bash
http://127.0.0.1:8000
```

---

## System Workflow

1. Capture video frames from webcam
2. Detect human face using OpenCV
3. Preprocess image data
4. Predict emotion using trained AI model
5. Display prediction result in real time

---

## Application Preview

><img width="1224" height="847" alt="image" src="https://github.com/user-attachments/assets/f861e1bc-9a61-4883-ad5e-9575abbca56d" />

Example:

```md
![Preview](preview.png)
```

---

## Future Development

- Improve model accuracy
- Multi-face emotion detection
- Emotion statistics dashboard
- Cloud deployment
- User authentication system
- Mobile responsive interface

---

## Author

**Dimas Humam**  
Informatics Engineering Student

Interested in:
- Artificial Intelligence
- Computer Vision
- Cyber Security
- Machine Learning

---

## License

This project is licensed not under License.

---

## Repository Support

If you find this project useful, feel free to:

-  Star this repository
-  Fork this project
-  Share with others
