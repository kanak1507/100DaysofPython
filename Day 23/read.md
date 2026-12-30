# 🐢 Turtle Crossing Game

A classic arcade-style road-crossing game built with Python's `turtle` module and Object-Oriented Programming (OOP). Guide the turtle safely across multi-lane traffic—each successful crossing increases your score and speeds up the cars!

---

## 🎮 How to Play

* **Objective:** Cross from the bottom of the screen to the top finish line without colliding with any cars.
* **Controls:** Press the **`Up` Arrow** key to move the turtle forward.
* **Progression:** Every time you reach the top, your score increases by `1`, the turtle resets to the starting line, and traffic moves faster.
* **Game Over:** Colliding with any car ends the game and displays your final score. Click anywhere on the screen to close the window.

---

## 🗂️ Project Structure

```text
turtle-crossing/
├── main.py          # Main game loop, screen setup, and collision detection
├── player.py        # Player class handling turtle movement and finish-line checks
├── car_manager.py   # CarManager class handling car spawning, colors, and speed scaling
└── scoreboard.py    # Scoreboard class handling live score updates and the Game Over screen
```

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.x** (uses only built-in standard libraries: `turtle`, `time`, and `random`—no external packages required).

### Running the Game
1. Clone or download the project folder.
2. Open a terminal in the project directory and run:
   ```bash
   python main.py
   ```

---

## 🛠️ Key Concepts Practiced

* **Object-Oriented Programming (OOP):** Class inheritance (`Player` and `Scoreboard` inherit from `Turtle`) and modular code organization.
* **Animation & Frame Control:** Manual screen refreshes using `screen.tracer(0)` and `screen.update()`.
* **Event-Driven Input:** Keyboard listeners via `screen.listen()` and `screen.onkeypress()`.
* **Collision & Boundary Detection:** Distance-based collision checks and coordinate tracking.
