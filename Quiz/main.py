import pandas as pd
import turtle

screen = turtle.Screen()
screen.title("India States & UTs Game")

# Position the Turtle window near the top-right corner
screen.setup(width=750, height=750)

image = "map.gif"
screen.addshape(image)
turtle.shape(image)

dataset = pd.read_csv("coordinates.csv")
all_states = dataset["state"].to_list()
guessed_states = []

writer = turtle.Turtle()
writer.hideturtle()
writer.penup()

while len(guessed_states) < len(all_states):
    answer = screen.textinput(
        title=f"{len(guessed_states)}/{len(all_states)} States Correct",
        prompt="What's another state or UT's name? (Type 'Exit' to quit)"
    )

    if answer is None:
        break

    answer = answer.strip().lower()

    if answer == "exit":
        break

    if answer in all_states and answer not in guessed_states:
        guessed_states.append(answer)
        match = dataset[dataset["state"] == answer]
        writer.goto(match["x"].item(), match["y"].item())
        writer.write(answer.title(), align="center", font=("Arial", 7, "normal"))

# Show and save missed states if the player exited early
if len(guessed_states) < len(all_states):
    missed_states = [state for state in all_states if state not in guessed_states]

    # 1. Save missed states to a CSV file
    pd.DataFrame({"missed_states": missed_states}).to_csv("states_to_learn.csv", index=False)

    # 2. Display missed states on the map in red
    writer.color("red")
    for state in missed_states:
        match = dataset[dataset["state"] == state]
        writer.goto(match["x"].item(), match["y"].item())
        writer.write(state.title(), align="center", font=("Arial", 8, "normal"))

# End-of-game message (placed near the top so it doesn't overlap map labels)
writer.goto(0, 350)
if len(guessed_states) == len(all_states):
    writer.color("green")
    writer.write(
        "Congratulations! You got all 36 correct!",
        align="center",
        font=("Arial", 16, "bold")
    )
else:
    writer.color("blue")
    writer.write(
        f"Game Over! You got {len(guessed_states)}/{len(all_states)} right.",
        align="center",
        font=("Arial", 16, "bold")
    )

# def get_mouse_click_coor(x,y):
#     print(x,y)
#
# turtle.onscreenclick(get_mouse_click_coor)

turtle.mainloop()