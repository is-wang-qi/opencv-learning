#cropping
import cv2
import os

img = cv2.imread(os.path.join('.','data','0.jpg'))

print(img.shape)

#                       y,x
cropped_img = img[146:292,226:452]

cv2.imshow('img',img)
cv2.imshow('cropped_img',cropped_img)
cv2.waitKey(0)