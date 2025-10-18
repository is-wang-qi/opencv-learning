import cv2
from PIL import Image
from util import get_limits


yellow = [0,255,255]#  黄色在RGB空间内的数值
cap = cv2.VideoCapture(1)
while True:
    ret,frame = cap.read()
    hsvImage = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    lowerLimit, upperLimit = get_limits(color = yellow)

    #                  处理图像  区间值1    区间值2
    mask = cv2.inRange(hsvImage,lowerLimit,upperLimit) 
    
    mask_ = Image.fromarray(mask)
    bbox = mask_.getbbox()

    # print(bbox)
    if bbox is not None:
        x1,y1,x2,y2 = bbox
        frame = cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),5)
    
    cv2.imshow('frame',frame)
    cv2.imshow('mask',mask)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()