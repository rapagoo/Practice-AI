import torch

# 1. GPU 사용 가능 여부 확인 (True면 사용 가능)
print("GPU 사용 가능:", torch.cuda.is_available())

# 2. 사용 가능한 GPU 개수 확인
print("GPU 개수:", torch.cuda.device_count())

# 3. GPU 장치 이름 확인 (첫 번째 GPU)
if torch.cuda.is_available():
    print("GPU 이름:", torch.cuda.get_device_name(0))

# 4. 자동으로 디바이스 설정하기 (GPU가 있으면 cuda, 없으면 cpu)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("현재 사용할 디바이스:", device)