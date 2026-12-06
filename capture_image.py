
import cv2

camera = cv2.VideoCapture(0)

ret, frame = camera.read()

if ret:
    cv2.imwrite("captured_image.jpg", frame)
    print("Image captured successfully!")
else:
    print("Unable to capture image!")

camera.release()
