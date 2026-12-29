Main concepts
Create the snake Use several square Turtle objects, placed side by side, and store them in a list. A list lets your code manage all the segments together.

Animate the movement In a loop, move each body segment to the previous position of the segment in front of it. Work backward from the tail so positions aren’t overwritten. Then move the head forward.

Control the display Disable automatic Turtle updates with screen.tracer(0), then refresh with screen.update() in the loop. A short time.sleep() pause controls the speed.

Turn with the keyboard Use screen key bindings to connect arrow-key presses to functions that change the head’s direction. The snake keeps moving forward; pressing a key changes where it goes.
