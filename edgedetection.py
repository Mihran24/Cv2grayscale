import cv2 
import numpy as np
import matplotlib.pyplot as plt
image = cv2.imread('rename.jpg')


gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
sobely = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
combinedsobel = cv2.bitwise_or(sobelx.astype(np.uint8), sobely.astype(np.uint8))
cv2.imshow('Proccessed Image', combinedsobel)
plt.show()