import cv2
import numpy as np

image = cv2.imread('pika.png')
cv2.imshow('Original Image', image)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Erosion of Image
image = cv2.imread('pika.png')

kernel = np.ones((7, 7), np.uint8)
eroded = cv2.erode(image, kernel, iterations = 10)

cv2.imshow('Eroded Image', eroded)

cv2.waitKey(0)
