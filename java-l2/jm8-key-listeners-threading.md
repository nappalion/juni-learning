### KEY LISTENERS IN JAVA

Today, we are going to learn how to make our programs respond to different keys being pressed! There are a lot of similarities here to click handlers. We are going to set up a `keyPressed()` method that gets called every time a key on the keyboard is pressed. That method will check which key was pressed, run some code accordingly, and then call `repaint()`.

Create a new applet in BlueJ (for the next project). You can clear all of the starter code in the applet file. Then, you can either have the student copy and paste in from this [template code file](https://static.junilearning.com/java2/jm8-key-listener-starter.java) file or have them type it in while lightly explaining the different pieces.

Based on what the student saw last time with the click handlers, see if the student can explain what the different methods in the template do and how they are related.

### JM8 PROJECT 1: PACMAN EATER

SOLUTION LINK :<https://static.junilearning.com/java2/jm8-pacman-eater.java>

Explain to the student that we are going to build a PacMan who moves around with the arrow keys. His mouth always points in the direction he's doing, and the player receives a point every time the PacMan eats a ball on the screen. (Or even better, share your screen and demo the game.)

The `init()` method is called first to initialize the program. Here, we want to set the background color with `setBackground(Color.black);` and call `addKeyListener(this);`.

Now, have the student set up the code for drawing the PacMan, but represented as a full yellow circle. Which global variables do we need to make?

In the `keyPressed()` method, show the student how to get the numerical representation of the key that was pressed with `e.getKeyCode()`, and then how we check which key it was with conditionals. Have the student write the appropriate conditionals to change the location of the PacMan according to which key was pressed. Don't forget to call `repaint()` at the end of the method.

Test and debug the code until we have a yellow ball that can be moved around with the arrow keys!

Now, have the student turn the yellow circle into a true PacMan whose mouth always points in the direction he is moving. Which global variable do we need to make? You may need to refresh the student on `g.fillArc()`. Its last two parameters are the starting angle of the arc (0 degrees = 3:00 on a clock) and then the number of degrees the arc spans (counterclockwise), the latter of which is constant in this program because the PacMan always has the same body, but the location of its mouth just changes.

Test and debug the code until we have PacMan moving around with the arrow keys!

Now, have the student add a red ball to the screen. Which global variables do we need to make?

In order to detect collisions between the PacMan and the ball, in our `paint()`method, we need to check on their relative positioning. First, let's create variables to represent the true X and Y centers of the PacMan and the ball. (We should remember how to do this from the Click Circle project.)

Now we can compare these coordinates to check if there is a collision. If the student is not already familiar with this concept from Python Level 1, explain how we look at the absolute value of the difference between Xs and Ys and check if it's a sufficiently small number (like 10), in which case there is a collision.

Every time there is a collision, the ball should move to a new random location on the screen, and our score should be incremented.

Test and debug the code until we see the correct behavior with the PacMan and the ball!

Lastly, have the student write the score on the screen with `g.drawString(str, x, y)`.

Bonus: Add another ball to the game with a different color which results in -100 points if it is eaten!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### THREADING IN JAVA

What if we want something to happen in our game continuously, without having to click the mouse or press a key? To do this, we need to create a `run()` method in our program that contains an infinite loop repeating the action. We also need to create a **thread** to run this code.

A thread is an independent path of execution within a program. Many threads can run at the same time within a program. We will start with just one thread.

Create a new applet in BlueJ (for the next project). Then, you can either have the student copy and paste in from this [template code file](https://static.junilearning.com/java2/jm8-thread-starter.java) or have them type it in while lightly explaining the different pieces.

It's important to understand here that we're creating a global `Thread t` object and starting the thread in `init()`. Then, all of the code in `run()` will run repeatedly.

### JM8 PROJECT 2: DISCO BALL

SOLUTION LINK :<https://static.junilearning.com/java2/jm8-disco-ball.java>

Explain to the student that we are going to build a disco ball at the center of our screen that flashes random colors.

Which global variables do we need to make? The only thing that will change for now is the color. Have the student set this up.

Again, inside our `run()` method, we will have an infinite loop that continuously executes the code that should continue to run. In this case, we simply want to keep changing our random color. Have the student set this up and don't forget to call `repaint()` at the end. You may have to remind them how to create an infinite loop in Java.

Now, have the student write the `paint()` method to render the graphics we want.

Test and debug the code until we have a very flashy disco ball!

Let's say we want to control the rate at which the colors are changing. The way we do this is by telling the `Thread t` to **sleep** for a certain number of milliseconds. Show the student the `try... catch`syntax for doing so at the end of `run()`. They can experiment with the timing as desired.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM8 PROJECT 3: PACMAN EATER ANIMATED

SOLUTION LINK :<https://static.junilearning.com/java2/jm8-pacman-eater-animated.java>

Explain to the student that we are going to create a new version of the PacmanEater game from earlier where the Pacman moves continuously, you only have to press the arrow keys once to change direction, and the PacMan's mouth is animated. (Or even better, share your screen and demo the game.)

Have the student take what we have learned and set up everything except the mouth animation. In the class header, you will need `extends Applet implements KeyListener, Runnable`. You may have to provide a hint that we actually want the key presses to change the `arcAngle` so that in `run()`, we can look at the `arcAngle`to determine which direction the PacMan should be moving.

Test and debug the code until the PacMan can move around as desired, eating the ball and getting points.

Now, let's add in the mouth animation. How can we keep track of whether the mouth should be open or closed? Guide the student to store the state in a global boolean variable, switch it between true and false in our `run()` code, and use it in our `paint()` method to either draw a full circle or the PacMan shape.

Test and debug the code until the game works as desired. Feel free to brainstorm and add in more bonus features!
