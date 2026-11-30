from ultralytics import YOLO

# 모델 불러오기
model = YOLO("yolo26n-seg.pt")

# 추론 실행
results = model("sample.png", conf=0.25, iou=0.45)

# 결과
results[0].show()  # 결과 이미지 표시
results[0].save("output.png")  # 결과 이미지 저장