import cv2
import os

# Create images folder if not exists
if not os.path.exists('images'):
    os.makedirs('images')

# Ask user name
name = input("Enter your name: ")

cap = cv2.VideoCapture(0)

count = 0

print("Press 's' to save image | Press 'q' to quit")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Error capturing frame")
        break

    cv2.imshow("Capture Images", frame)

    key = cv2.waitKey(1)

    # Press 's' to save image
    if key == ord('s'):
        filename = f"images/{name}_{count}.jpg"
        cv2.imwrite(filename, frame)
        print(f"Saved: {filename}")
        count += 1

    # Press 'q' to quit
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()