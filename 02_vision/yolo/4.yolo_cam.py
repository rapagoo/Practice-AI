import cv2
from ultralytics import YOLO

print("OpenCV version:", cv2.__version__)
model = YOLO("yolo26n.pt")
#model = YOLO("best.pt")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) # 0: 기본 카메라, 1: 외장 카메라
 
while cap.isOpened():
    ret, frame = cap.read() # True/False, ndarray/None
    if (not ret) or (cv2.waitKey(1)==27): # 27키코드는 ESC키
        print("프레임이 없거나 ESC키가 눌려짐")
        break
 
    results = model.predict(frame, conf=0.25, verbose=False)
    cv2.imshow("Camera", results[0].plot())
 
cap.release()
cv2.destroyAllWindows()
