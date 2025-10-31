### GRS13 PROJECT 1: PERPETUAL MOTION

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS13-Perpetual-Motion>

The goal of this project is to introduce students to `while True:` loops which they will use for games. The student will make a loop which makes their turtle go forward every iteration, and will also make event listeners which can turn the turtle left or right.

Start the project out by telling your student they are going to learn about how to make a program run forever.

Ask your student what causes a `while` loop to stop. See if they can come up with a loop which will never stop using `True`.

Have them put their `while True:` at the bottom of their file. Explain to them that this loop will run forever, so any code which goes after this loop will never get reached.

Now have them create a turtle (with the turtle shape) and have the turtle move forward by 1 every iteration of the loop.

To wrap up, have them create two functions to go with two corresponding event listeners, one which turns the turtle left and the other which turns the turtle right.

Now, have your student answer the following questions:

- What is a `while True:` loop at what is it used for?
- Why do we have to put `while True:` loops at the end of our code?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS13 PROJECT 2: STAY INBOUNDS

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS13-Stay-Inbounds>

The goal of this project is to introduce students to `break` statements and to show them how the x-coordinate and y-coordinates of a turtle can be used to establish a container. The student will write a program that continuously makes a turtle move forward that can turn left and right. The student will also draw a square border, and if the turtle touches this border, the `while True:` loop will break and make the turtle write "Game Over."

Tell your student that we will be doing a similar project to last time, but that our game will now have a way to reach "Game Over."

Have your student set up their code from their previous project in this new file. Make sure to quiz them a bit on how the various parts go together while doing this.

Next, have your student create another turtle which we will use to draw the border. Discuss with your student how they can draw a square with side lengths of 400 which has their turtle in the center?

If your student is still working on their geometry, it is okay to help them out a bit, but if they are farther along have them figure out on their own that the turtle should start at (-200, 200) if they are drawing the square by turning right.

Next, discuss with your student where the lines that we have drawn are in regards to their positions on the Cartesian plane. You may want to discuss simple line equations like x = 200 or y = 200 if they are confused by this concept.

Ask your student how we can find out where the turtle is on the Cartesian plane. How then would we know using `xcor()` or `ycor()` that we have gone out of bounds?

Have your student work through that they will need to create an if statement in their loop which checks to see if the turtle's x-coordinate is less than -200 or greater than 200, or if the turtle's y-coordinate is less than -200 or greater than 200.

Within this if statement, the student will add a `break` statement which causes a `while` loop to cease and also call `write()` to display that they have reached "Game Over."

Now, have your student answer the following questions:

- How do we stop our game?
- How do we know if our turtle is out of bounds?
- In this project, how did we use a conditional to know when to stop our loop?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS13 PROJECT 3: FLUID MOTION

SOLUTION LINK :<https://replit.com/@JuniLearning/Python-Level-1-ScreenUpdate>

Have the student start by initializing a variable for the turtle and the screen.

Have the student create for loop to draw a circle, then run it to test it out.

Have the student add the line `screen.tracer(0)` after the screen initialization. Explain how this line of codes disables all screen updates so we don't see anything showing up on the screen. Run the code to show the student nothing happens.\
**Note** A good comparison with this is a flip book. To see movement in a flip book you have to flip through the pages. If you don't flip through the pages, you don't see what's going to happen on the other pages! Screen

Now introduce `screen.update()` and how it updates "flips the page/screen" to the next page to see the drawings! First, have the student put `screen.update()` inside of the loop and talk about how we can still see each step the turtle takes because we update the screen after each step. Next, have the student move the code outside of the loop to show how the turtle updates the screen after the full circle has been drawn.

Now add in a while True loop and play around with moving the turtle forward after the circle is drawn, then update the screen.

Comment out the `.forward()` and replace it with a turn command and see how this changes the animation.

Finally, have the student clear their turtle drawing at the beginning of the loop by adding `TURTLE_NAME.clear()` so that it looks like the entire circle is moving!

Once this project is complete, take some time to revisit a past project with the student and apply `screen.update()` to create a more fluid animation.

### GRS13 PROJECT 4: BOUNCY BALL ROOM

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS13-Bouncy-Ball-Room>

Show the student the final solution. How do you think we will build this? What will need to be stored in the list?

First, have the student draw the boundary box. Remember, we can have a special turtle just for drawing the boundary (you can give the students the coordinates for the boundary).

Then, have the student set up the list of 10 red circular turtles that each start from a random location within the boundary box.

How do we make the balls keep moving? We have to put the `forward()` command into a `while True:` loop. This is like the forever block in Scratch! Remind the student how while loops work, and discuss with them why a `while True:` loop would repeat forever.

**Instructor Note:** When using while True loops in the code, be careful to always call a canvas-modifying command like `t.forward(0)` in the body of the loop, otherwise the page will be prone to freezing in the browser.

Now, let's make the balls bounce off of the boundary. Have the student create a new function called `checkCollision(ball)`. How do we use coordinates and conditionals to check if the ball is out of bounds and make it turn around if it is?

Make sure that the student understands the ball variable referencing the specific ball in the list is being passed into the `checkCollision()` function, so that the function can access its coordinates and tell it to turn.

**Challenge:** Add an additional set of 10 blue balls to your Bouncy Ball Room!

**Challenge:** Use `screen.update()` to give your Bouncy Ball Room project smooth animation.

Now, have your student answer the following questions:

- How do the turtles stay inside of the boundary?
- How does a `while True:` loop work? How do they relate to while loops?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS13 PROJECT 5: TURTLE COLLISION

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Turtle-Collision?skipMigration=1>

The goal of this project is to introduce students to collisions between two different turtle objects. The student will code two turtles with random colors that both move forward indefinitely which can turn left or right. If the turtles crash into each other, they will both change colors, and one of the turtles will write "Collision!".

Start by having a quick discussion with your student on how we can determine whether or not the turtles are close enough together to be considered a collision.

Encourage your student to think about how we could figure out if two turtles are overlapping -- how do we know where our turtles are on the screen? (Their coordinates!)

If the difference between the turtles' x and y coordinates is small enough, that means they must be touching!

- Help the student visualize this by drawing a number line and placing two points on it.
- Then walk the student through how they can figure out how far these two points are from each other by finding their difference.
- You can move the points closer or further to show the student how the difference changes

What happens if the difference between the turtles' coordinates is negative?

- Example: If turtle `t1` is at x = 0 and turtle `t2` is at x = 100, we'd calculate the difference of `t1.xcor() - t2.xcor())` to equal -100.
- Explain why in cases like this we'd need to use absolute value to figure out if the distance between two turtles is actually small enough to overlap.
- Show them how to use the `abs()` function to convert an integer to its absolute value.

Have them work through this project as independently as possible.

Note that if you only check if the turtles are exactly in the same place, the game will not function like you would want it to since the turtles have width and height.

Ask your student if there is something they can do to compensate for the turtle's width and height.

Once they have finished, have your student answer the following questions:

- What is the relationship between absolute value and distance?
- Explain in your own words how to find out if two turtles are colliding.\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

### GRS13 SUPPLEMENTAL PROJECT 1: LIGHT THE STARS

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS14-Light-the-Stars>

In Light the Stars, the player Turtle has until sunset to light up the 10 stars in the sky. Each star is in a random location, and when the turtle reaches a star, it draws a real star in its place. The player is continuously moving and its direction is controlled by the left and right arrow keys. The screen starts out with background color `rgb(195, 20, 50)`, and the redness continuously decreases throughout the game. The player turtle must light up all the stars by the time `r = 30`, otherwise it's game over!

CHALLENGING

### GRS13 SUPPLEMENTAL PROJECT 2: DODGEBALL

SOLUTION LINK :<https://replit.com/@JuniLearning/Grs13-Dodgeball>

Let's put a new spin on our Bouncy Ball Room project to program our turtle to play the classic game of dodgeball. To get our dodgeballs, first copy and paste your code from Bouncy Ball Room. Next, create a player turtle and program your player to move forward continuously and turn using the arrow keys. Your player should also turn when it hits the boundaries, just like the balls.\
**Hint:** you should be able to use your  `checkCollision(ball)`  function for this.

Let's program our turtle to start with ten lives and make sure those are displayed on the screen. Whenever the turtle gets hit by a dodgeball, program the turtle to move a new random position within the boundaries and subtract one from the lives. The game should continue **as long as the player has more than zero lives remaining**. When the game is over, make sure to have one of your turtles write "GAME OVER!"
