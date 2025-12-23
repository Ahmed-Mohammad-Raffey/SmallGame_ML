#  Hand Gesture Controlled Pong Game using Computer Vision

A real-time **Pong game controlled using hand gestures**, built with **Python**, **OpenCV**, and **cvzone**.  
Players control the paddles using their hands in front of a webcam — no keyboard or mouse required.

This project demonstrates how **computer vision and hand tracking** can be used to create interactive applications and games.

---

##  Features

- Real-time webcam-based gameplay  
- Hand gesture control using **cvzone HandTrackingModule**  
- Classic Pong-style mechanics  
- Ball resets automatically after each score  
- Score-based game ending system  
- Custom background, paddles, and ball images  
- Restart game (`R` key)  
- Quit game (`Q` key)  

---

##  How the Game Works

1. The webcam captures live video using **OpenCV**
2. **cvzone** detects hands and tracks their positions
3. Paddle movement is mapped to the vertical position of each hand
4. The ball moves continuously and bounces on:
   - Top and bottom walls
   - Player paddles
5. When a player misses the ball:
   - The opponent’s score increases
   - The ball resets to the center
6. The game ends when a player reaches the winning score

---

## Technologies Used

- **Python**
- **OpenCV**
- **cvzone**
- **NumPy**
- **Computer Vision**

---

##  Controls

| Action | Control |
|------|--------|
| Move Paddle | Move your hand up/down |
| Restart Game | Press `R` |
| Quit Game | Press `Q` |

---

## Project Structure

