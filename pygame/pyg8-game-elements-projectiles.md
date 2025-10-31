### PROJECTILES

Another common element of games is projectiles! Projectiles give us another way to interact with enemy sprites. Can you think of any games you like to play with projectiles?

- Have the student set up the width and height of the screen and create an alien actor that appears on the left side of the screen.

First, create a ZRect object named `p` with a width and height of `10`pixels. p will be our projectile.

Next, create a variable `fired` and set it equal to `False`. This variable will help us keep track if the projectile has been fired or not.

Now, we're going to fire the projectile to the right in a straight line whenever the space key is pressed. How can we do this? First, we need to change `fired` to `True` when the space key is pressed.

- Have the student do this in the `on_key_down()` function.

When the projectile has not been fired, the projectile's position is the same as the position of the alien, and the projectile does not appear on the screen. When the projectile has been fired, the projectile moves to the right, and the projectile appears on the screen.

- Have the student add the appropriate code in the update and draw functions.

When the projectile reaches the end of the screen, change `fired` back to `False`.

### PYG8 PROJECT 1: TARGET SHOOT

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg8_target_shoot.py>

Show the student the final solution. What are the different components of the game? How do the actors interact with each other? How many screens does the game have?

Make a start screen so that the player needs to press enter to start the game.

Use the left, right, and up arrow keys to move the ninja around on the screen and jump on the platforms.

Press space to shoot a ninja star in the direction that the ninja is facing. When the ninja star hits a target, platform, or the side of the screen, the ninja star disappears and returns to the ninja. The ninja can only shoot one ninja star at the time, so until the ninja star hits a target, platform, or the side of the screen, the ninja can't shoot another. How can we keep track which way the ninja star should be thrown?

When the ninja star hits the target, the target moves to a different location on the screen.

The player needs to hit 10 targets before time runs out. If the player succeeds, display a winning message on the end screen. If the time runs out, the player loses.

**Bonus**: Add different levels to your game!

### FIRING MULTIPLE PROJECTILES

What if we wanted our alien to be able to shoot multiple projectiles at a time? How can we do this? We can store them in a list!

- Have the student create an empty list to store the projectiles.

Whenever the space key is pressed, create a new projectile and add it to the list.

In the `update()` function, we can loop through the projectile list and update the position of each projectile.

- Have the student add the code so that each of the projectiles fire towards the right of the screen, and have the student update the `draw()` function so that the projectiles are visible.

In the update function, have the student add the code to check if any of the projectiles have reached the end of the screen and if so, remove that projectile from the list.

### PYG8 PROJECT 2: ASTEROID SHOOT

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg8_asteroid_shoot.py>

Show the student the final solution. What are the different components of the game? How do they interact with each other?

When the game starts, the player is presented with a start screen, and the player needs to press the enter key to start the game.

The player can move the rocket left and right at the bottom of the screen by using the left and right arrow keys.

When the space key is pressed, the rocket shoots white lasers at the falling asteroids. When a laser hits one of the asteroids or reaches the top of the screen, the laser disappears.

- **Instructor's Note**: Since it's possible for the laser to collide with multiple rocks at the same time, you first need to check if the projectile is in the list before removing it in order to prevent an error.

After an asteroid is hit with a laser, it resets to a random position at the top of the screen.

If any asteroid reaches the bottom of the screen or hits the rocket, the player loses, and the game ends.

The speed of the asteroids increases every five seconds, making the game more and more difficult.

When the game ends, display the amount of time that the player has lasted. The player can press enter to play the game again or press the escape button to quit.

**Bonus**: Add a high score to your game!
