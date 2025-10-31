### GRAVITY AND WIND

**Reference Code**: [https://static.junilearning.com/pygame/pyg5_gravity](https://static.junilearning.com/pygame/pyg5_gravity.py)

In some of our games, we might want actors to move around in a more realistic way. We can do this by introducing **forces**. Forces cause objects to change their speeds over time. In the real world we experience many forces all of the time. **Gravity** is the force that drags you downward towards Earth's surface. In our game, we can add a gravity force that drags actors or other objects downward towards the floor. This can help us create more realistic movement in our games!

To start with, let's just make a ball that moves downward at a constant rate.

- Have the student create a new project and create a ball actor with the `"beach_ball"` image.
- Add dynamic attributes for the xspeed and yspeed of the ball. Set the yspeed to `3`.
- Define a draw and update method. In the update method, have the student type: `ball.x += ball.xspeed` and `ball.y += ball.yspeed`.

When we run the program the ball will move downward at a constant rate. If we want the ball to get faster as it is moving downward, then we should increase the yspeed of the ball every time the update method is called.

- Add a global `GRAVITY` variable and set it equal to `0.1`. We are starting with a small value that will let us see the ball's movement more clearly.
- In the update method, before you update the position of the ball, type `ball.yspeed += GRAVITY`. This will increase the downward speed of the ball every time the update method is called.
- What is the speed of the ball after 10 updates? After 20 updates?
- What happens if you increase or decrease the value of the `GRAVITY`variable?

Next, let's make the ball bounce off of the floor.

- In your update function, after you update the position of the ball, add a line of code to reverse the ball's yspeed if it goes off of the bottom of the screen.
- One more thing that we should do when the ball bounces is to set the position of the ball back inbounds. Have the student also write `ball.bottom = HEIGHT`.
- **Instructor Note**: For best results, check for a bounce after you update the speed and position of the ball (see the order in the reference code).
- Let the ball bounce for a while. Does the ball always come back to the same height? Depending on the order of your commands and random rounding errors, the ball will most likely start to gain or lose height as it bounces. That's usually not a problem in our games, so we don't need to worry about that now.

We could also add wind to our games which would push actors to the left or right in a similar way to how gravity was able to push an actor downward.

- What extra global variable will we need to make?
- What do we need to add to our update method to let the wind affect the speed of the ball?
- Add a global `WIND` variable and set it equal to `0.05`.
- In your update function, write `ball.xspeed += WIND`. This will apply wind that pushes the ball to the right.
- What happens when the `WIND` variable is negative? What if it is zero?

### PYG5 PROJECT 1: KEEP UP

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg5_keep_up.py>

Create a ball actor and give it dynamic attributes for the xspeed and yspeed.

Create global `GRAVITY` and `score` variables.

Define a draw function where we show the score and draw the ball.

In our update function, using our `GRAVITY` variable, update the x and y positions using the xspeed and yspeed variables, and make the ball bounce off of the left and right walls.

Create an `on_mouse_down()` event listener that checks if the click position collides with the ball actor. If so, set the yspeed of the ball to -3, set the xspeed to a random value between -15 and 15, and increment the global score variable.

Make the ball bounce off of the right wall by adding a conditional to check `if ball.right > WIDTH: ball.right = WIDTH; ball.xspeed = -ball.xspeed`. Do the same for the left wall.

**Bonus**: To increase the difficulty, add a small amount of wind to your game.

**Bonus**: Everytime the ball is clicked, play a sound with: `sounds.pop_new.play()`.

### FRICTION

**Friction** is the force that slows down objects that are touching other objects. For example if you take your (mouse, phone, pencil, etc.) and slide it across the table, it does not slide forever. Friction slows it down until it stops moving. Next, we will learn how to introduce friction into our games. Friction will gradually decrease the speed of an actor who is moving. We can decrease the speed of an actor by multiplying the value of the xspeed and yspeed variables by some number that is slightly less than 1.

Create a ball actor and position it so that its bottom is touching the bottom of the screen.

Create dynamic variables xspeed and yspeed variables for the ball. Set the `xspeed` equal to `10` and the `yspeed`equal to `0`.

Create a global `FRICTION` variable and set it equal to `0.95`.

In the update function, type `ball.xspeed *= FRICTION` and `ball.yspeed *= FRICTION`. This will decrease the value of the xspeed and yspeed variables as the program runs which will quickly decrease the speed of the ball when it is moving fast and slowly decrease the speed of the ball when it is moving slow.

Run the program. Test different values for the starting `xspeed` and `FRICTION` variable. What happens with a higher friction value? A lower value? What happens if we set the friction value to something greater than 1?

### PYG5 PROJECT 2: GOLF

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg5_golf.py>

Create actors for the golf ball, hole, and flag.

Create dynamic attributes for the xspeed and yspeed of the ball.

Make global variables for the `FRICTION` and the number of `strokes`.

Position the hole in the center of the screen and place the flag above the hole. When the player clicks on the screen, set the xspeed and yspeed of the ball actor to move the ball towards where the player clicked.

Define the draw function. It should set the background color to green using `screen.fill((50,100,50))`. Then it should display the number of strokes in the top left corner and draw the flag, hole, and ball.

In the update function, apply friction to decrease the ball's xspeed and yspeed. Next, update the position of the ball based on its xspeed and yspeed. Finally, add conditionals to make the ball bounce off of the walls.

Define an on_mouse_down event listener that takes in the mouse's position as a parameter.

- We should only be able to hit the ball if it is not moving, so add in a conditional that checks if the absolute value of the ball's xspeed and yspeed are less than 0.5.
- Inside of that conditional, create variables for the `mouseX` and `mouseY`. Set the ball's xspeed to the `(mouseX - ball.x) / 10`. This will set new xspeed of the ball after we have "hit" it. Using this equation will make the ball move faster if we click farther away from it and slower if we click closer.
- Set the ball's yspeed to the `(mouseY - ball.y) / 10`.
- Increase the value of the global strokes variable by 1.

**Bonus**: When the player sinks a shot, set the number of strokes back to zero and move the hole to a new random location.

**Bonus**: To make the game more difficult, add small `XWIND` and `YWIND`global variables that push the golf ball in the x and y directions.

### PYG5 PROJECT 3: BALL PIT

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg5_ball_pit.py>

Create a list of 10 ball actors. Give each actor a random location. Then give each actor random dynamic attributes for the xspeed and yspeed.

Create global variables for `GRAVITY` and `FRICTION`

Define the draw method, which should draw each ball to the screen.

Define the update method.

- In the method, use the GRAVITY variable to change the yspeed of each ball.
- Then multiply the xspeed and yspeed by the FRICTION variable to slow the ball down.
- Then update the position of the ball based on the xspeed and yspeed.
- If any of the balls have gone offscreen, reverse the speed and set the position of the ball back on screen.

Create an `on_key_down` event listener that randomizes the location, xspeed, and yspeed of each ball if the space key is pressed.

Define an `on_mouse_down` event listener that takes in the mouse click position. Loop through the list of balls. Use the `collidepoint()` method to check if any of the balls were clicked. If so, then set the xspeed and yspeed of that ball to a random value.

**Bonus**: Add wind to your game. Whenever the user presses the left arrow key, decrease the wind. Whenever the user presses the right arrow key, increase the wind. When the player presses the spacebar, set the wind back to zero.
