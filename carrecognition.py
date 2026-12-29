import cv2,os, time

alotofframes=cv2.VideoCapture("Cars.mp4")
carcascade=cv2.CascadeClassifier("cars.xml")

while(alotofframes.isOpened()):
    returnValue, semarf=alotofframes.read()
    if returnValue==False:
        continue

    cargrey=cv2.cvtColor(semarf,cv2.COLOR_BGR2GRAY)
    cars=carcascade.detectMultiScale(cargrey,1.1,3)

    for car in cars:
        x,y,w,h=car
        cv2.rectangle(semarf,(x,y),(x+w,y+h),(0,255,255))

    cv2.imshow("vroom vroom, beep beep",semarf)
    Key=cv2.waitKey(10)
    if Key==27:
        break
