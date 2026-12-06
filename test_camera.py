
import cv2

camera = cv2.VideoCapture(0)

if camera.isOpened():
    print("Camera is working!")
else:
    print("Camera not detected!")

camera.release()
