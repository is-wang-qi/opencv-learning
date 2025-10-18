import cv2
import mediapipe as mp
import os

output_dir = './data'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# read image    读取图像
img_path = './data/face.png'
img = cv2.imread(img_path)

H,W,_=img.shape

# detect faces  检测图像人脸
mp_face_detection = mp.solutions.face_detection

while mp_face_detection.FaceDetection(model_selection=0,min_detection_confidence=0.5):
    img_rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    out = mp_face_detection.FaceDetection(model_selection=0,min_detection_confidence=0.5).process(img_rgb)

    if out.detections is not None:
        for detection in out.detections:
            location_data = detection.location_data
            bbox = location_data.relative_bounding_box

            x1,y1,w,h=bbox.xmin,bbox.ymin,bbox.width,bbox.height

            x1 = int(x1*W)
            y1 = int(y1*W)
            w = int(w*W)
            h = int(h*W)

            #   框选人脸
            # img = cv2.rectangle(img,(x1,y1),(x1+w,y1+h),(0,255,0),10)

            # blur faces    模糊人脸
            img[y1:y1+h,x1:x1+w,:] = cv2.blur(img[y1:y1+h,x1:x1+w,:],(50,50))

    cv2.imshow('img',img)
    cv2.waitKey(0)

# save image    保存计算机
cv2.imwrite(os.path.join(output_dir,'output.png'),img)