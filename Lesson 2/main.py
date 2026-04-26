import cv2
import numpy as np

image = cv2.imread('pika.png')
cv2.imshow('Original Image', image)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Erosion of Image
image = cv2.imread('pika.png')

kernel = np.ones((5, 5), np.uint8)
eroded = cv2.erode(image, kernel, iterations = 1)

cv2.imshow('Eroded Image', eroded)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Blur Image
image = cv2.imread('pika.png')

blurred = cv2.blur(image, (5, 5))
cv2.imshow('Blurred Image', blurred)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Gaussian Blur
image = cv2.imread('pika.png')

gaussian = cv2.GaussianBlur(image, (5, 5), 0)
cv2.imshow('Gaussian Blurred Image', gaussian)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Resize using scale factor
image = cv2.imread('pika.png')

resized = cv2.resize(image, (300, 300))
cv2.imshow('Resized Image', resized)

cv2.waitKey(0) 
cv2.destroyAllWindows()

# Image Bordering
image = cv2.imread("pika.png")

border = cv2.copyMakeBorder(
    image, 20, 20, 20, 20,
    cv2.BORDER_CONSTANT,
    value = [0, 0, 255] # Red Border

)

cv2.imshow('Image with border', border)

cv2.waitKey(0)
cv2.destroyAllWindows()

