import cv2
import mediapipe as mp
import os
import argparse

def process_img(img,face_detection,W,H):
    img_rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    out = face_detection.process(img_rgb)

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
        
    return img

args = argparse.ArgumentParser()
#   照片
# args.add_argument("--mode",default='image')
# args.add_argument("--filePath",default='./data/face.png')

#   视频
# args.add_argument("--mode",default='video')
# args.add_argument("--filePath",default='./data/video/0video.mp4')

#   摄像头
args.add_argument("--mode",default='webcam')
args.add_argument("--filePath",default='None')

args = args.parse_args()

output_dir = './data'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)


# detect faces  检测图像人脸
mp_face_detection = mp.solutions.face_detection

while mp_face_detection.FaceDetection(model_selection=0,min_detection_confidence=0.5) :
    if args.mode in ["image"]:
        #read image
        img = cv2.imread(args.filePath)
        H,W,_=img.shape

        img = process_img(img,mp_face_detection.FaceDetection(model_selection=0,min_detection_confidence=0.5),W,H)


        # save image    保存计算机
        cv2.imwrite(os.path.join(output_dir,'output.png'),img)
    elif args.mode in ['video']:
        cap = cv2.VideoCapture(args.filePath)
        ret,frame = cap.read()

        output_video = cv2.VideoWriter(os.path.join(output_dir,'output.mp4'),cv2.VideoWriter_fourcc(*'MP4V'),25,(frame.shape[1],frame.shape[0]))
        while ret:
            frame = process_img(frame,mp_face_detection.FaceDetection(model_selection=0,min_detection_confidence=0.5),W,H)
            
            output_video.write(frame)
            ret,frame = cap.read()
        cap.release()
        output_video.release()
    elif args.mode in ['webcam']:
        cap = cv2.VideoCapture(0)
        ret,frame = cap.read()
        while ret:
            frame = process_img(frame,mp_face_detection.FaceDetection(model_selection=0,min_detection_confidence=0.5),W,H)
            
            cv2.imshow('frame',frame)
            cv2.waitKey(25)
            ret,frame = cap.read()
        cap.release()
