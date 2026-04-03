import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime

path = 'images'
images = []
classNames = []

# Load images
for file in os.listdir(path):
    img = cv2.imread(f'{path}/{file}')
    images.append(img)
    classNames.append(os.path.splitext(file)[0].split('_')[0])  # remove _0, _1

print("Loaded Images:", classNames)

# Encode faces
def findEncodings(images):
    encodeList = []
    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encodes = face_recognition.face_encodings(img)
        if len(encodes) > 0:
            encodeList.append(encodes[0])
    return encodeList

encodeListKnown = findEncodings(images)
print("Encoding Complete")


def markAttendance(name):
    with open('attendance.csv', 'r+') as f:
        data = f.readlines()
        nameList = []

        for line in data:
            entry = line.split(',')
            nameList.append(entry[0])

        if name not in nameList:
            now = datetime.now()
            timeString = now.strftime('%H:%M:%S')
            f.writelines(f'\n{name},{timeString}')

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    # Resize frame (faster)
    imgSmall = cv2.resize(img, (0,0), None, 0.25, 0.25)
    imgSmall = cv2.cvtColor(imgSmall, cv2.COLOR_BGR2RGB)

    # Detect faces
    faces = face_recognition.face_locations(imgSmall)
    encodes = face_recognition.face_encodings(imgSmall, faces)

    for encodeFace, faceLoc in zip(encodes, faces):

        # Compare faces
        matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)

        matchIndex = np.argmin(faceDis)

        # Set threshold for better accuracy
        if matches[matchIndex] and faceDis[matchIndex] < 0.5:
            name = classNames[matchIndex].upper()
            color = (0, 255, 0)
            markAttendance(name)   # ADD THIS LINE
        else:
            name = "UNKNOWN"
            color = (0, 0, 255)

        # Scale back coordinates
        y1, x2, y2, x1 = faceLoc
        y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4

        # Draw rectangle
        cv2.rectangle(img, (x1,y1), (x2,y2), color, 2)
        cv2.rectangle(img, (x1,y2-35), (x2,y2), color, cv2.FILLED)

        # Put name text
        cv2.putText(img, name, (x1+6, y2-6),
                    cv2.FONT_HERSHEY_COMPLEX, 1, (255,255,255), 2)

    cv2.imshow('Advanced Face Recognition', img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()