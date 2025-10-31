### GRS14 PROJECT 1: SPACE EATER

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Space-Eater>

The goal of this project is for the student to combine everything together that they have learned throughout the course. The student will make a player Turtle which tries to eat as many red targets as possible, which move in random directions around the boundary box. Every time the Turtle or a target hits the boundary, it bounces off in the opposite direction (i.e. turns 180 degrees). The Turtle is continuously moving forward by itself, and the left and right arrow keys control its direction. The score (the number of targets eaten) is written in the top left corner of the screen.

This project will review everything we have covered in this course! Show the student the Space Eater game. Let's plan out what we'll need to do.

Discuss with your student which turtle objects will we need to create (boundary box drawer, scorekeeper, player turtle, and targets). How will we store the 10 targets? Which event listeners will we need? How will we check for when the player hits a target?

Have the student program this game as independently as possible!

**Instructor Note:** To avoid the targets getting stuck at the boundary, the student should also initialize them slightly within the boundary box.

For students who have been introduced to the screen tracer/update functionality, here is the [Speedy Space Eater](https://replit.com/@JuniLearning/GrS12-Speedy-Space-Eater#main.py) solution. Note that the player turtle only moves forward 1 pixel each iteration of the loop, since the game has been sped up significantly.

Now, have your student answer the following questions:

- How did you plan out the different features?
- How would you increase the score you get from each target by 2?
- How would you implement a time limit?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS14 SUPPLEMENTAL PROJECT 1: TURTLE RUN

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Turtle-Run>

In Turtle Run, the player Turtle tries to eat as many blue targets as possible, while the orange enemies move left and right across their lanes. The player moves with the arrow keys, and the game ends if the player hits an enemy. The score (the number of targets eaten) is written in the top left corner of the screen.

MEDIUM

### GRS14 SUPPLEMENTAL PROJECT 2: TARGET PRACTICE

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Target-Practice>

In Target Practice, the player Turtle stays in the center of the screen and turns left and right with the arrow keys. When the space key is pressed, the Turtle fires a yellow bullet toward the target. The objective is to hit the target as many times as possible!

CHALLENGING

### GRS14 SUPPLEMENTAL PROJECT 3: PONG

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Pong>

Program the classic two-player game Pong, where each player controls ones paddle up and down and tries to keep the ball in play!

**Instructor Note**: This is a very challenging Master Project, particularly getting all of the logic and geometry correct for the ball bouncing. Feel free to provide the student with some or all of the code from the `changeBallDirection(context)` function in the solution to help with the angle geometry. You will also have to introduce how to customize the Turtle's shape, covered under GrS13 Bonus Concepts.

CHALLENGING

### GRS14 SUPPLEMENTAL PROJECT 4: FIDGET SPINNER

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Fidget-Spinner>

Program this animated fidget spinner! The space key increases the turn speed, and the down arrow decreases the turn speed. The trick is to continuously redraw the static image of a fidget spinner, oriented in the right direction!

**Instructor Note**: This is another challenging Master Project. You will also have to introduce how to use global variables and to disable animation, covered under GrS13 Bonus Concepts.

CHALLENGING

### GRS14 SUPPLEMENTAL PROJECT 5: SNAKE

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Snake>

Program the classic game Snake, where the snake grows at it eats the target, but if it touches itself or the wall, it's game over! Hint: You will need to use a list of Turtles to represent the snake's body.

**Instructor Note**: This is a very challenging project. We recommend familiarizing yourself with the logic for how each of the snake's body segments are updated before starting this project with your student.

Also, the `time.sleep()` function does not currently work in the Juni coding environment, so the student should work on this project in repl.it.
