import os
import cv2

# read image
image_path = os.path.join('.','data','0.jpg')

img = cv2.imread(image_path)


# write image

cv2.imwrite(os.path.join('.','data','0_out.jpg'),img)

# visualize image
# 可视化

cv2.imshow('image',img)
cv2.waitKey(0)

