
import cv2

image = cv2.imread("captured_image.jpg")

if image is not None:
    cv2.imshow("Pit Finder - Input Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found!")
