import cv2
import time
import cvzone
import random
from cvzone.HandTrackingModule import HandDetector

cap=cv2.VideoCapture(0)
cap.set(3,640)
cap.set(4,480)

detector = HandDetector(maxHands=1,detectionCon=0.85,minTrackCon=0.85)

timer = 0
stateResult = False
startGame = False
score = [0,0]

while True:
    imgBG = cv2.imread("Resources/BG.png")

    success,img = cap.read()

    imgScaled=cv2.resize(img,(0,0),None,0.875,0.875)
    imgScaled=imgScaled[:,80:480]

    hands,img = detector.findHands(imgScaled)

    if startGame:
        if stateResult is False:
            timer = time.time() - initialTime
            cv2.putText(imgBG,str(int(3-timer+1)),(605,435),cv2.FONT_HERSHEY_DUPLEX,3,(255,255,255),4)

            if timer>4:
                stateResult = True
                timer = 3

                playerMove = 0
                if hands:
                    hand = hands[0]
                    fingers = detector.fingersUp(hand)
                    if fingers == [0,0,0,0,0]:
                        playerMove = 1
                    if fingers == [1, 1, 1, 1, 1]:
                        playerMove = 2
                    if fingers == [0,1,1,0,0]:
                        playerMove = 3


                randomNumber = random.randint(1,3)
                imgAi = cv2.imread(f'Resources/{randomNumber}.png',cv2.IMREAD_UNCHANGED)
                imgBG = cvzone.overlayPNG(imgBG,imgAi,(149,310))

                if (playerMove == 1 and randomNumber == 3) or \
                    (playerMove == 2 and randomNumber == 1) or \
                        (playerMove == 3 and randomNumber == 2):
                            score[1]+=1
                            if score[1] == 10:
                                score[0] = 0
                                score[1] = 0

                if (playerMove == 3 and randomNumber == 1) or \
                    (playerMove == 1 and randomNumber == 2) or \
                        (playerMove == 2 and randomNumber == 3):
                            score[0]+=1
                            if score[0] == 10:
                                score[0] = 0
                                score[1] = 0

                print(playerMove)

    imgBG[233:653,795:1195] = imgScaled

    if stateResult:
        imgBG = cvzone.overlayPNG(imgBG, imgAi, (149, 310))

    cv2.putText(imgBG, str(int(score[0])), (410, 215), cv2.FONT_HERSHEY_DUPLEX, 2, (255, 255, 255), 4)
    cv2.putText(imgBG, str(int(score[1])), (1116, 215), cv2.FONT_HERSHEY_DUPLEX, 2, (255, 255, 255), 4)

    cv2.imshow("Image",imgBG)
    cv2.waitKey(1)
    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)
        if fingers == [0, 1, 0, 0, 0]:
            startGame=True
            initialTime = time.time()
            stateResult = False