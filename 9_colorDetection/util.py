import numpy as np
import cv2

def get_limits(color):
    #   color为要检测的颜色
    c = np.uint8([[color]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)

    lowerLimit = hsvC[0][0][0] - 10,100,100
    upperLimit = hsvC[0][0][0] + 10,255,255

    lowerLimit = np.array(lowerLimit,dtype=np.uint8)
    upperLimit = np.array(upperLimit,dtype=np.uint8)

    #   lowerLimit与upperLimit为检测颜色区间的两个值
    return lowerLimit, upperLimit
