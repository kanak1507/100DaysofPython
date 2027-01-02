# 🗺️ India States & UTs Quiz

A map guessing game built with Python's `turtle` module and `pandas`. Name India's states and union territories, and each correct answer appears on the map.

## 🎮 How to Play

* Type the name of a state or UT in the pop-up box. Capital letters don't matter.
* The box title shows your score so far.
* Type `Exit` or press **Cancel** to quit.
* If you quit early, the names you missed appear in red and are saved to `states_to_learn.csv`.

## 🗂️ Project Structure

```text
Quiz/
├── main.py              # Game loop, answer checking and map labels
├── map.gif              # Map shown as the game background
├── coordinates.csv      # Each state/UT name with its x, y position
└── states_to_learn.csv  # Names missed in the last game you quit
```

You need Python 3 and `pandas`.

```bash
pip install pandas
cd Quiz
python main.py
```

## 🛠️ Key Concepts Practiced

* Reading and writing CSV files with `pandas`
* Filtering a DataFrame to find a state's coordinates
* List comprehension to collect missed answers
* Custom shapes and text writing with `turtle`
