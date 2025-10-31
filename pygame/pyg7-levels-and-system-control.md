### GAME SCREENS

In games, we often have different game screens. For example, pause screen, start screen, etc. In Pygame, we can use global variables to keep track of which screen we should be on.

- Have the student set up the width and height of the screen and create an alien actor that appears at the center of the screen.

Let's make a start screen for our program where the user needs to press the space button to start the game to see the alien. We'll need a variable `gameState` that keeps track of which screen the game should display.

- Have the student create the `gameState` variable and set it equal to `"start"`.

When the space key is pressed, `gameState` should be changed to `"play"`.

- Have the student do this in the `on_key_down()` function.

When gameState is "start", we only want to display the text that says "Press Space to Play!". When gameState is "play", we only want the alien to be drawn on the screen. We can use conditionals in our `draw()` function to check what the gameState is and display the correct items on the screen accordingly.

- Have the student add the appropriate conditional statements in the draw function so that only text is displayed on the start screen and disappears to show the alien once the space key is pressed.

### TIME MODULE

In Python, there's a `time` module that handle's time-related tasks. In order to use it, we must write `import time` at the top of our program.

Let's change our program so that when the alien reaches the right end of the screen, the game stops for 1 second before resetting the alien's position to the left of the screen. We can do so by using the `time.sleep(s)` function which pauses the game for `s` seconds.

### PYG7 PROJECT 1: ALIEN CATCH

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg7_alien_catch.py>

Show the student the final solution. How many screens does the game have? How does the movement of the alien change as the game progresses?

Add a start screen where the user needs to press the enter button to start the game.

- **Instructor's Note**: To reference the enter button, the student will need to use `keyboard.kp_enter`. If the student has a return key, the student will need to use `keyboard.RETURN`.

Alien is continuously moving across the screen, and the user needs to press the space button to stop the alien.

If the alien stops on top of the target square, the user gets a point, and the speed of the alien increases. If the alien reaches the right end of the screen or the alien misses the target square, then the user loses a life.

Before the alien resets back on the left, pause the program for 1 second to give the user time to prepare for the next round.

When the user runs out of lives, show the end screen. The user can press enter/return to play the game again or press the escape button to quit by calling the `quit()` function.

### CLOCK

In games, sometimes we want to schedule some game event to occur at a later time. For example, maybe we want an enemy to appear every 5 seconds, or maybe we want a powerup to appear every 60 seconds. We can do so by using Pygame Zero's built-in **Clock**.

First, let's set up our code so that when the alien is clicked, the alien looks hurt.

- Have the student do this in their code

Let's set up our alien so that it returns back to normal after a second instead of staying hurt. How can we do this? We'll first need to write the function called `setAlienNormal()` that sets the alien's image back to normal.

- Have the student define the `setAlienNormal()` function.

It's tempting to use `time.sleep()` here; however, this function isn't suitable in this situation. `time.sleep()` stops all game activity, and we want the game to go on running and animating. Instead, we can use Pygame Zero's built-in Clock to schedule functions in advance.

Show the student how to use `clock.schedule_unique(setAlienNormal, 1.0)` which calls the `setAleinNormal()` function after `1.0` seconds. The `schedule_unique()` function takes in two parameters: the function's name and the amount of seconds the game should wait before the specified function is called.

- Have the student add the code so that `clock.schedule_unique()` is called when the alien is clicked.

`clock.schedule_unique()` only calls the function once. What if we wanted to call a function repeatedly? For example, what if we wanted our alien to periodically move to a random location on the screen every second? We can use `clock.schedule_interval(functionName, interval)` to schedule a function to be called repeatedly where `interval` is the interval in seconds between calls to `functionName`.

- Have the student define the function `moveRandom()` where the alien moves to a random location on the screen.
- Have the student add the code where `clock.schedule_interval(moveRandom, 0.5)` is called when the space key is pressed.

What if we no longer want a function to be called repeatedly? We can use the `unschedule(functionName)` function which unscheduled a function that has been previously called.

- Have the student call the `unschedule()` function when the `"s"`button is pressed.

### PYG7 PROJECT 2: BEACH BALL DODGE

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg7_beach_ball_dodge.py>

Show the student the final solution. How many screens does the game have? What is displayed on each screen? What are the different components of the game? What happens to the blue square as time progresses?

A start screen pops up at the beginning of the game. The user needs to press the space key in order to start the game.

The blue square uses the up/right/down/left arrow keys to move in four directions on the screen. The beach balls move left and right across the screen at a fixed pace.

Create the function `increaseSize()` that increases the size of the square by using `inflate_ip(w, l)` which increases the width of the square by `w` and the length of the square by `l`. `increaseSize()` should be called every `5` seconds.

Create the function `increaseTimer()` which increases the timer variable by `1`. `increaseTimer()` should be called every second.

How can we make sure the program starts calling increaseSize and increaseTimer repeatedly only when the game starts? How can we make sure the program stops calling increaseSize and increaseTimer once the game ends?

When the player loses, the game shows the end screen which displays how long the player was able to last. The player is able to press the space key to play the game again or press the escape key to quit.

### LEVELS

In order to make our games more interesting, we can make different levels so that the player is continuously challenged. In gameplay, there are two different types of levels: randomized levels and pre-generated levels.

Pre-generated levels have set characteristics that are predetermined. For example, pre-generated levels often look like different game maps for different levels, certain powerups showing up in specific places, etc.

In contrast, randomized levels have components that aren't predetermined. For example, locations of gems are random, enemies spawn in random positions, etc.

Oftentimes, many game levels will have a mix of pre-generated and randomized components.

How can we keep track of which level we are on? Similarly to screens, we can use global variables!

### PYG7 PROJECT 3: NUMBER COUNT

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg7_number_count.py>

Show the student the final solution. What are the different components of the game? How do they interact with each other? How many screens are there in the game? What options are on each screen?

On the start screen, the player is asked to select whether to play in easy, medium, or hard mode.

The player starts with 3 blocks. As the player finishes each level, the number of blocks grows by 1 each time.

When a level starts, all of the purple tiles display the numbers. Once the player presses the block that displays "1", the other blocks stop displaying the numbers, and the timer starts. When the correct number block is selected, a chime is played, and the block has its number displayed.

How can we keep track of which number comes next in the order?

Throughout the game, there's music playing in the background. We can use `music.play("tune.mp3")` to play the track `tune.mp3` in the background.

When time runs out, the player loses a life. If the player loses all three lives, the game is over, and the end screen is displayed. The player has the option to play again or quit by pressing the space key or the escape key respectively.

When the player beats all 15 levels, the player has won the game! The end screen is displayed with a message congratulating the player, and the player has the option to play again or quit.

**Bonus**: Have the student implement a pause menu where the player has the option to continue, restart, or quit the game. The player can also stop or start sounds and music from the pause menu.

- **Instructor's Note**: Show the student how to use `music.pause()`and `music.unpause()` to pause and unpause the background music.

### PYG7 SUPPLEMENTAL PROJECT 1: DIAMOND CHASE

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg7_diamond_chase.py>
