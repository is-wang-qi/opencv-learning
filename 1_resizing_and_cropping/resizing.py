#resizing
import os
import cv2

img = cv2.imread(os.path.join('.','data','0.jpg'))

#                               x,y
resized_img = cv2.resize(img,(340,220))

print(img.shape)
print(resized_img.shape)
#输出为(y,x,)

cv2.imshow('img',img)
cv2.imshow('resized_img',resized_img)
cv2.waitKey(0)
