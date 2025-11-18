import os

import cv2

img = cv2.imread(os.path.join('thesis', 'whiteboard.jpg'))
print(img.shape)

cv2.line(img, (100, 150), (1200, 2000),(0, 255, 0), 3)

cv2.rectangle(img, (200, 350), (500, 550), (255, 0, 0), 5 )
cv2.circle(img, (800, 450), 50, (255, 0, 0), 5 )
cv2.putText(img, 'hey you', (800, 650),cv2.FONT_HERSHEY_SIMPLEX, 2,(255, 255, 0), 2)
cv2.imshow('img', img)
cv2.waitKey(0)
