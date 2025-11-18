import os

import cv2

img = cv2.imread(os.path.join('thesis', 'panda.WEBP'))

k_size = 7

img_blur = cv2.blur(img, (k_size, k_size))
img_median = cv2.medianBlur(img, k_size)
cv2.imshow('img', img)
cv2.imshow('img_blur', img_blur)
cv2.imshow('img_median', img_median)
cv2.waitKey(0)