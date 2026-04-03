import cv2
import face_recognition
import os

path = 'images'
images = []
classNames = []

# Step 1: Load images
for file in os.listdir(path):
    img = cv2.imread(f'{path}/{file}')
    images.append(img)
    classNames.append(os.path.splitext(file)[0])

print("Loaded Images:", classNames)

# Step 2: Encode faces
def findEncodings(images):
    encodeList = []

    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encodes = face_recognition.face_encodings(img)

        if len(encodes) > 0:
            encodeList.append(encodes[0])
        else:
            print("Face not detected in one image!")

    return encodeList

encodeListKnown = findEncodings(images)

print("Encoding Complete")
print("Total Encodings:", len(encodeListKnown))