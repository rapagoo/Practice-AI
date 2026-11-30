# Author kccistc KSH
import cv2
from ultralytics import YOLO
import socket
import threading
import time
import re
def plot_counter(img, label1, org):
    font= cv2.FONT_HERSHEY_SIMPLEX
    fontScale = 1
    color = (0,255,0)
    thickness = 2
    cv2.putText(img, label1, org, font, fontScale, color, thickness, cv2.LINE_AA)

model = YOLO('yolov8n.pt')

cap = cv2.VideoCapture(0)
HOST = "10.10.16.36"
PORT = 5000
ADDR = (HOST,PORT)
recvFlag = False
rsplit = []
cds = 0
temp = 0.0
humi = 0.0
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
	s.connect((HOST, PORT))
	def sendingMsg():
		s.send('[SHR_PYT:PASSWD]'.encode())
		time.sleep(0.5)
		s.send('[HM_CON]GASOFF\n'.encode())
		while True:
			data = input()
#			data = bytes(data, "utf-8")
			data = bytes(data+'\n', "utf-8")
			s.send(data)
		s.close()
	def gettingMsg():
		global rsplit
		global recvFlag
		while True:
			data = s.recv(1024)
			rstr = data.decode("utf-8")
			rsplit = re.split('[\]|\[@]|\n',rstr)  #'[',']','@' 분리
			recvFlag = True;
			#print('recv :',rsplit)

		s.close()
	threading._start_new_thread(sendingMsg,())
	threading._start_new_thread(gettingMsg,())
except Exception as e:
	print('%s:%s'%ADDR)
	sys.exit()
print('connect is success')

lampFlag = False
while cap.isOpened():
    success, frame = cap.read()
    
    if success:
        org = (30, 30)
        results= model(frame)
        
        annotated_frame = results[0].plot()
        
        for result in results:
            if result.boxes.cls is None:
                continue
#            print(result.names)
            names = model.names
            person_id = list(names)[list(names.values()).index('person')]
            person_cnt = results[0].boxes.cls.tolist().count(person_id)
#            print(person_id)
#            print(person_cnt)
            putString = '%ss     : %g' % (names[int(person_id)],person_cnt)
            plot_counter(annotated_frame, putString, org)

            if person_cnt != 0:
                    if  lampFlag == False:
                        s.send('[HM_CON]GASON\n'.encode())
                        lampFlag = True
                    else:
                        if person_cnt >= 5 :
                            s.send('[HM_CON]INTRUDER\n'.encode())


            else:
                    if lampFlag == True:
                        s.send('[HM_CON]GASOFF\n'.encode())
                        lampFlag = False

#        cv2.imshow("YOLOv8 Inference", annotated_frame)
        if cv2.waitKey(1)&0xFF == ord("q"):
            break
        if recvFlag:
            print('recv :',rsplit)
            if rsplit[2] == 'SENSOR':
                cds = int(rsplit[3]);
                temp = float(rsplit[4]);
                humi = float(rsplit[5]);
            recvFlag = False
#        total_det_per_class = '%g %ss \n  온도 %ss  습도 %ss 조도 %ss' % (person_cnt, names[int(person_id)],rsplit[3],[4],[5])
#            print(total_det_per_class)

#        putString = '%g %ss ' % (person_cnt, names[int(person_id)])
        putString = 'temperature : %g ' % (temp)
        org = org[0], org[0] + 30
        plot_counter(annotated_frame, putString, org)

        putString = 'humidity     : %g ' % (humi)
        org = org[0], org[0] + 60
        plot_counter(annotated_frame, putString, org)

        putString = 'illuminance  : %g ' % (cds)
        org = org[0], org[0] + 90
        plot_counter(annotated_frame, putString, org)
        cv2.imshow("YOLOv8 Inference", annotated_frame)
    else:
        print("cap.read fail")
        break
    
cap.release()
cv2.destroyAllWindows()

