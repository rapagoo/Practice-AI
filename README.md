# Practice-AI

온디바이스AI SW개발 과정의 **Python·머신러닝·비전 AI 실습 코드**입니다. (2026.07 ~)

Python 기초에서 시작해 pandas, scikit-learn, TensorFlow를 거쳐 YOLO로 직접 모은 데이터셋을 학습하고, 엣지 보드에서 추론하는 데까지 이어집니다.

- 환경: Jupyter Notebook, Python 3, WSL2(GPU), Jetson Nano, TOPST AI-G(예정)
- 라이브러리: pandas, matplotlib·seaborn, scikit-learn, TensorFlow/Keras, PyTorch, Ultralytics YOLO, OpenCV, MediaPipe, PySide6

> KCCI 수업 실습을 따라 작성한 코드가 바탕입니다. 노트북 안의 공공 API 키는 `YOUR_API_KEY`로 바꿔 두었습니다. 모델 가중치(`.pt`, `.keras`)와 이미지 데이터셋은 용량 때문에 넣지 않았습니다. 노트북은 실행 결과(출력)를 지우고 코드와 설명만 남겼습니다. 강사 배포 코드는 `reference/`에 따로 두었습니다.

## 실습 목록

| 단계 | 주제 | 상태 | 폴더 |
|---|---|---|---|
| 01 | Python 기초 → 데이터 분석 → 머신러닝 | ✅ | [01_python_ml](01_python_ml) |
| 02 | 비전 AI: CNN, YOLO 커스텀 학습, 손 제스처 | ✅ | [02_vision](02_vision) |
| 03 | TOPST AI-G 보드에서 온디바이스 AI | ⬜ 2주 진행 예정 | [03_topst_ai_g](03_topst_ai_g) |

⬜ 예정 · 🟨 진행 중 · ✅ 완료

### 01_python_ml (2026.07)

| 노트북 | 내용 |
|---|---|
| `day0715`, `day0716` | 변수, 자료형 변환, 조건문·반복문, 문자열 포매팅, 알고리즘 기초 문제 |
| `day0720` | 딕셔너리와 JSON, 함수, 모듈화 (`cal.py`) |
| `day0721` | 객체 지향(VO 클래스), 자료구조(배열·연결 리스트 구현), CSV, 공공 API(영화 박스오피스 JSON/XML) |
| `day0722` | pandas 인덱싱(`loc`/`iloc`), Boolean indexing, group by, 시각화 (Titanic, 서울시 지하철 승하차 데이터) |
| `day0723` | scikit-learn: SVM, 회귀, 분류, 비지도 학습(K-means, 엘보 방법) |
| `day0724`, `day0724_2` | PySide6 GUI, 날씨 API(`weather.py`), selenium 이미지 수집 |
| `day0727` | k-fold 교차 검증, Keras 모델 평가 |
| `day0728` | OpenCV 웹캠, CNN, YOLOv5 객체 인식, Roboflow 데이터셋, MediaPipe 손 랜드마크 |

### 02_vision (2026.07 ~ 10)

| 폴더 | 내용 |
|---|---|
| `tensorflow/` | WSL2에서 GPU 확인, MNIST CNN 학습과 틀린 이미지 분석 |
| `yolo/` | Ultralytics 추론 → 결과 저장 → OpenCV로 표시 → 웹캠 실시간 추론, PyTorch GPU 확인. `6.numbers.ipynb`: Roboflow로 만든 숫자(0~9) 데이터셋으로 YOLO 커스텀 학습 |
| `gesture/` | MediaPipe 손 랜드마크로 직접 모은 제스처 데이터(`*.csv`), PySide6 + OpenCV 웹캠 앱 |

### 03_topst_ai_g

TOPST AI-G 보드로 진행하는 2주 온디바이스 AI 수업 실습을 일차별로 기록할 예정입니다. 이 수업에서 만드는 프로젝트는 별도 Project 리포로 관리합니다.

### reference: 강사 제공 코드

| 폴더 | 내용 |
|---|---|
| [reference/python_tcp](reference/python_tcp) | Jetson Nano에서 쓴 Python 소켓 서버·클라이언트(스레드로 송수신 분리), YOLOv8n으로 웹캠 속 사람 수를 세는 `person_count.py`, 센 값을 IoT 서버로 보내는 `person_count_client.py` |

## 배운 점

- **데이터 → 모델 → 장치의 흐름:** pandas로 데이터를 다루는 것에서 시작해, 직접 라벨링한 데이터셋으로 YOLO를 학습하고 웹캠에서 실시간으로 돌리는 데까지 한 번에 이어 보았습니다. 이 경험은 Jetson Nano에서 YOLOv8-pose + TensorRT로 동작하는 [Project-Mugunghwa](https://github.com/rapagoo/Project-Mugunghwa)와 PC용 [Project-WorkoutPoseChecker](https://github.com/rapagoo/Project-WorkoutPoseChecker)로 이어졌습니다.
- **학습은 GPU, 추론은 작은 장치:** WSL2에서 GPU 학습 환경을 맞추는 것과, 같은 모델을 엣지 보드에서 빠르게 돌리는 것이 서로 다른 문제라는 것을 알게 됐습니다.
