from ultralytics import YOLO
import cv2

# 모델 불러오기
model = YOLO("yolo26n.pt")
#model = YOLO("yolo26n-seg.pt")
# 추론 실행
results = model("sample.png", conf=0.25, iou=0.45)

# 결과
result = results[0]
print(f"Objects detected: {len(result.boxes)}")

# OpenCV로 출력
cv2.namedWindow("Result", cv2.WINDOW_NORMAL)
cv2.imshow("Result", result.plot())

cv2.waitKey(0)
cv2.destroyAllWindows()