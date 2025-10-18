import os
import cv2

img = cv2.imread(os.path.join('.','data','1.jpg'))

print(img.shape)

# line
#            起点       终点      颜色      粗细
cv2.line(img,(100,150),(300,450),(0,255,0),3)
#               x,y

# rectangle
#                  起点      终点      颜色      粗细(-1为填充)
cv2.rectangle(img,(200,350),(450,600),(0,0,255),-1)

# circle
#               圆心     半径  颜色    粗细
cv2.circle(img,(200,200),15,(255,0,0),10)

#text
#               文本        位置      字体                     尺寸  颜色    粗细
cv2.putText(img,'Hey you!',(300,300),cv2.FONT_HERSHEY_COMPLEX,2,(255,255,0),2)


cv2.imshow('img',img)
cv2.waitKey(0)