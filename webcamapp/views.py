from django.shortcuts import render
from django.http import StreamingHttpResponse, JsonResponse
import cv2
import numpy as np
from tensorflow.keras.models import load_model

model = load_model('model_file.h5')
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']

current_emotion_counts = {label: 0 for label in labels}
camera_on = False  # state global

def index(request):
    return render(request, 'webcamapp/index.html')

def gen_frames():
    global current_emotion_counts
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    while camera.isOpened():
        if not camera_on:
            break
        success, frame = camera.read()
        if not success:
            break

        emotion_counts = {label: 0 for label in labels}

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(80, 80)
        )

        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            roi_gray = cv2.resize(roi_gray, (48, 48))
            roi_gray = roi_gray.astype('float32') / 255.0
            roi_gray = np.expand_dims(roi_gray, axis=0)
            roi_gray = np.expand_dims(roi_gray, axis=-1)

            prediction = model.predict(roi_gray, verbose=0)
            label = labels[np.argmax(prediction)]
            emotion_counts[label] += 1

            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            cv2.putText(frame, label, (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (36,255,12), 2)

        current_emotion_counts = emotion_counts

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    camera.release()

    

def video_feed(request):
    return StreamingHttpResponse(gen_frames(),
                content_type='multipart/x-mixed-replace; boundary=frame')

def emotion_count_feed(request):
    return JsonResponse(current_emotion_counts)

def toggle_camera(request):
    global camera_on
    camera_on = not camera_on
    return JsonResponse({'camera_on': camera_on})
