import os


import cv2

image_path = os.path.join('thesis', 'input.jpg')
img = cv2.imread(image_path)

cv2.imwrite(os.path.join('4.1','thesis', 'input.jpg'), img)
cv2.imshow('image', img)
cv2.waitKey(5000)