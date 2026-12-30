# Day 22: Classic Arcade Pong

A two-player recreation of the classic arcade game **Pong**, built in Python using the `turtle` graphics module and Object-Oriented Programming (OOP).

---

## Features
* **Two-Player Controls:** Independent vertical paddle movement with top and bottom screen boundary limits.
* **2D Ball Physics:** Smooth diagonal movement with velocity-based reflections off top/bottom walls and paddles.
* **Dynamic Gameplay:** Increasing ball speed on paddle hits and automatic ball reset when a player scores.
* **Live Scoreboard:** Real-time score tracking for both the left and right players.

---

## Controls

| Player | Move Up | Move Down |
| :--- | :--- | :--- |
| **Left Player** | `W` | `S` |
| **Right Player** | `Up Arrow` | `Down Arrow` |

---

## Project Structure
* `main.py` — Initializes the game window, binds keyboard controls, and runs the main game loop.
* `paddle.py` — Defines the `Paddle` class (inherits from `Turtle`) for paddle rendering and vertical movement.
* `ball.py` — Defines the `Ball` class (inherits from `Turtle`) for diagonal movement, wall/paddle bounces, and position resets.
* `scoreboard.py` — Defines the `Scoreboard` class to display and update player scores.

---

## How to Run
Make sure Python 3 is installed (the `turtle` module comes built into Python's standard library):

```bash
python main.py
```
