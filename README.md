# 🎯 Face Recognition Attendance System

This project is a real-time face recognition-based attendance system built using Python, OpenCV, and the face_recognition library.

## 🚀 Features

* Capture face images using webcam
* Encode faces for recognition
* Real-time face detection
* Mark attendance automatically with timestamp
* Unknown face detection

## 🛠️ Technologies Used

* Python
* OpenCV
* face_recognition
* NumPy

## 📁 Project Structure

```
face-recognition-attendance/
│── images/
│── src/
│   ├── capture_img.py
│   ├── face_encoding.py
│   ├── face_recognition_advanced.py
│   ├── webcam_test.py
│── attendance.csv
│── requirements.txt
│── README.md
```

## ▶️ How to Run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Capture images:

```
python src/capture_img.py
```

3. Run face recognition:

```
python src/face_recognition_advanced.py
```

## 📌 Output

* Recognized faces are labeled on screen
* Attendance is stored in `attendance.csv`

## ✨ Future Improvements

* Add GUI
* Add database (SQLite/MySQL)
* Improve accuracy with deep learning

## 👨‍💻 Author

Your Name
