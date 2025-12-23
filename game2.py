import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import numpy as np

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

print("width", cap.get(3))
print("height", cap.get(4))

# Importing images
imgBackground = cv2.imread("Resources/era_resized.png")
imgGameOver = cv2.imread("Resources/gameOver2.png")
imgBall = cv2.imread("Resources/Ball.png", cv2.IMREAD_UNCHANGED)
imgBat1 = cv2.imread("Resources/bat1.png", cv2.IMREAD_UNCHANGED)
imgBat2 = cv2.imread("Resources/bat2.png", cv2.IMREAD_UNCHANGED)

# Hand Detector
detector = HandDetector(detectionCon=0.8, maxHands=2)

# Variables
ballPos = [640, 360]
speedX = 20
speedY = 20
gameOver = False
score = [0, 0]
WIN_SCORE = 10   # 🆕 winning score

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    imgRaw = img.copy()

    hands, img = detector.findHands(img, flipType=False)

    img = cv2.addWeighted(img, 0.2, imgBackground, 0.8, 0)

    # Hand logic
    if hands:
        for hand in hands:
            x, y, w, h = hand['bbox']
            h1, w1, _ = imgBat1.shape
            y1 = y - h1 // 2
            y1 = np.clip(y1, 20, 415)

            if hand['type'] == "Left":
                img = cvzone.overlayPNG(img, imgBat1, (59, y1))
                if 59 < ballPos[0] < 59 + w1 and y1 < ballPos[1] < y1 + h1:
                    speedX = -speedX
                    ballPos[0] += 30

            if hand['type'] == "Right":
                img = cvzone.overlayPNG(img, imgBat2, (1195, y1))
                if 1195 - 50 < ballPos[0] < 1195 and y1 < ballPos[1] < y1 + h1:
                    speedX = -speedX
                    ballPos[0] -= 30

    # 🆕 SCORE + BALL RESET LOGIC
    if ballPos[0] < 40:
        score[1] += 1
        ballPos = [640, 360]
        speedX = abs(speedX)

    elif ballPos[0] > 1200:
        score[0] += 1
        ballPos = [640, 360]
        speedX = -abs(speedX)

    # 🆕 GAME OVER CONDITION
    if score[0] == WIN_SCORE or score[1] == WIN_SCORE:
        gameOver = True

    if gameOver:
        img = imgGameOver
        cv2.putText(
            img,
            f"{score[0]} : {score[1]}",
            (520, 360),
            cv2.FONT_HERSHEY_COMPLEX,
            2.5,
            (200, 0, 200),
            5
        )

    else:
        # Ball movement
        if ballPos[1] >= 500 or ballPos[1] <= 10:
            speedY = -speedY

        ballPos[0] += speedX
        ballPos[1] += speedY

        img = cvzone.overlayPNG(img, imgBall, ballPos)

        cv2.putText(img, str(score[0]), (300, 650),
                    cv2.FONT_HERSHEY_COMPLEX, 3, (255, 255, 255), 5)
        cv2.putText(img, str(score[1]), (900, 650),
                    cv2.FONT_HERSHEY_COMPLEX, 3, (255, 255, 255), 5)

    img[580:700, 20:233] = cv2.resize(imgRaw, (213, 120))

    cv2.imshow("Image", img)

    key = cv2.waitKey(1)
    if key == ord('r'):
        ballPos = [640, 360]
        speedX = 20
        speedY = 20
        score = [0, 0]
        gameOver = False

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
