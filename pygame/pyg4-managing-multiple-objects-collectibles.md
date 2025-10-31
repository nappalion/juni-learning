### LISTS

What if we wanted to create multiple aliens? It would be a hassle to write code for each of these aliens separately. Instead, we can save all of the aliens in a list and use a loop to call commands on each alien.

- Have the student define `WIDTH` and `HEIGHT` variables for the screen.

How would we use a loop to create 10 alien actors? Once they set up the loop, have the student create an empty list called aliens and add an alien actor to the list.

- **Instructor Note**: Your student should already be familiar with how to create an empty list with `aliens = []` and how to add things to a list with `aliens.append(a)`, but if they did not previously take Python Level 1: Graphics Superstar, you should go over those concepts with the student here.

Show the student how to draw each of the aliens using `for alien in aliens: alien.draw()` in the draw function.

Now, let's make our aliens move! First, create a dynamic attribute for the xspeed of each alien by adding `a.xspeed = 5` before we add the alien actor to the list in the for loop. Next, show the student how to update the position of each alien in the update function by using `for alien in aliens: alien.x += xspeed`.

- Have the student make the aliens change direction if they hit the side of the screen.

### PYG4 PROJECT 1: BOUNCY BALL ROOM

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg4_bouncy_ball_room.py>

Create the ball actors with random x and y coordinates and add them all to a list. Set the xspeed and yspeed attributes of each ball to random values.

Define the draw function. Inside the function loop through the list of bouncy balls and draw each on the screen.

In our update function, we need to do two things:

- Move each ball in the list
- Make a ball bounce if it hits a wall

Create a function called `checkCollision(ball)` that checks if the ball is touching a wall. Notice how we can't simply use `ball.x` or `ball.y` to check if the ball goes out of bounds. Because `ball.x` and `ball.y` refer to the x and y coordinate of the center of the ball, half of the ball goes off the screen before it bounces back. Instead, we need to check if the sides of the ball hit the walls of the screen. We can do so by using `ball.top`, `ball.left`, `ball.right`, `ball.bottom`.

In order to make the bouncy balls bounce off of the walls, we need to multiply either the ball's xspeed or yspeed by `-1` depending on which wall the ball is bouncing off of. This will change the direction of the ball's movement and make it appear like it is bouncing off of the wall.

### NESTED LOOPS

In our Bouncy Ball Room project, the balls bounce off of the walls but don't interact with each other. How can we update our Bouncy Ball Room project so that the balls bounce off of each other? We can use nested loops! First, let's make the function `checkBallCollision(b1, b2)` which takes in two bouncy balls as its parameters.

- Have the student finish the `checkBallCollision()` function so that the xspeed and yspeed of b1 and b2 are multiplied by -1 if b1 and b2 collide.

As we loop through all of the bouncy balls in the balls list in our update function, we'll need to loop through the list again inside the for loop in order to check if the current bouncy ball has collided with any of the other bouncy balls.

- Have the student add a second for loop and call the `checkBallCollision()` function.

### PYG4 PROJECT 2: FALLING SQUARES

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg4_falling_squares.py>

Show the student the final solution. How are squares moving? What happens to the line of squares each time the blue square is clicked?

Define the function `resetSquares()` that resets the positions of the squares to the top of the screen and scrambles the order of the blue and red squares. `resetSquares()` is called every time the user clicks the blue square or when the line of squares reaches the bottom of the screen.

Notice how it looks like the relative order of the squares changes every time the squares are reset, but the horizontal positioning of the squares themselves seem fixed. How can we achieve this? We can use a list to keep track of the possible x coordinates of the squares.

Since all of the squares are falling together at the same time, we only need to check the y coordinate of one of the squares to see if it has reached the bottom of the screen.

Every time the blue square is clicked, the speed of the squares increases so that the squares fall faster. Create a `speed` variable that keeps track of how fast the squares are falling and increase this variable whenever the user clicks on the blue square.

### PYG4 PROJECT 3: JEWEL CATCH

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg4_jewel_catch.py>

Show the student the final solution. How can we move the spaceship? How are the gems and the bombs moving on the screen?

Show the student how to set the background color of the screen to white with `screen.fill((255, 255, 255))`.

Set up the list of 5 gem actors and the list of 4 bomb actors. Set each gem and bomb to start at a random x position, and set the xspeed of each actor to be a random number between 1 and 3. How can we make sure that the gems and bombs aren't clumped together at the start of our game?

Create a function `moveShip()` that controls the ship's movement. The spaceship can only move left and right using the left and right arrow keys. How can we prevent the spaceship from moving off the screen?

Update the position of the gems and the bombs so that they are continuously falling downwards.

Create the function `checkGemCollision(gem)`. If the gem reaches the bottom of the screen or if the rocket catches the gem, the gem should be reset to the top of the page. If the rocket catches the gem, the player earns 5 points.

Create the function `checkBombCollision(bomb)`. If the bomb reaches the bottom of the screen or if the rocket gets hit with a bomb, the bomb should reset to the top of the screen. If the rocket gets hit with a bomb, the player loses 10 points.

The gems and the bombs are moving left and right across the screen while they are moving downwards. Whenever a gem or bomb hits the left or right side of the screen, it changes direction. Add checks for these in the `checkGemCollision()` and `checkBombCollision()` functions.
