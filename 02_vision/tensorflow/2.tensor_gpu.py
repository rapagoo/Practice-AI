import tensorflow as tf

# 가용 GPU 목록 확인
gpus = tf.config.list_physical_devices('GPU')
print("Num GPUs Available: ", len(gpus))
for gpu in gpus:
    print("Device Name:", gpu)