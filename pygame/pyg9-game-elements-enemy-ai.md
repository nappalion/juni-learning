### PYG9 PROJECT 1: SHARK CHASE

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg9_shark_chase.py>

**Instructor Note**: With a younger student, consider changing the game to have a second diver or a jellyfish chase the player instead of a shark.

Show your student the finished Fish Bowl project. How does the player control the scuba diver? What happens when the diver collects a fish? What happens if the shark catches the diver? How does the shark behave? What happens when the player goes behind the seaweed?

Create the diver actor and add all of the necessary code to let the player control the diver with the up/down/left/right keys. The diver should be affected by gravity and friction. To get an "underwater" feel, apply friction in the x direction and y direction. The diver should also be prevented from going off the screen.

Add the shark that follows the player. Let's start by creating a shark actor with xspeed and yspeed attributes. Test your code here by setting the xspeed and yspeed of the shark to test values (3 and 0 for instance), and write the rest of the code to make the shark move based on its xspeed and yspeed.

Now that the basic movement is set up for the shark. Add a scheduled function that sets the direction of the shark every second.

Define a function `setDirection()` that calculates the shark's necessary xspeed and yspeed values to move towards the diver's current position. Feel free to look back at the PyG6 Golf project where we made a golf ball move towards the point that a user clicked. Test your code and make sure that the shark changes its direction every second.

Next, add in the seaweed actor. Modify the `setDirection()` function to check if the diver is fully inside of the seaweed. If so, The shark's xspeed and yspeed should be set to random values. This will give the effect of the shark "losing sight of the player".

From here, have the student finish the project as independently as possible. Make sure they test the code often.

Add in the code to end the game when the shark catches the player. Add any necessary global variables to keep track of the game state.

Add all of the necessary code to create a school of fish that swim by. The player should get points for every fish that they collect and the score should be displayed on the screen.

**Bonus**: Increase the speed of the shark as it spends more time chasing the player. When the player is hiding in the seaweed, slow the shark back down.

**Bonus**: Add more seaweed for the player to hide in.

**Bonus**: Add jellyfish or other sea creatures for the player to avoid or collect.

### PYG9 PROJECT 2: SPACE BATTLE

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg9_space_battle.py>

Demo the game for your student. How does the alien ship act? How do you think all of the lasers are created and stored in the game?

Create the alien actor. Give it dynamic attributes for the xspeed and health. Make the alien move straight until it hits a wall. When it hits a wall, it should switch directions and speed up.

Create a list `enemy_lasers` that will store all of the enemy's active lasers.

How can we make the enemy shoot at random intervals?

Define a function to shoot a laser from the alien ship. Start by making a laser fire from the enemy ship every 1 second.

In order to make it look like the alien is randomly firing, we can schedule multiple intervals of laser firing at once. Call the `alien_shoot()` function every 1 second, 1.3 seconds, .6 seconds, etc. until we have a lot of randomly timed lasers shooting from the alien ship.

Add the code needed to make a player rocket that can move left and right with the arrow keys. It should have a dynamic attribute for its health.

Create a list for the player's lasers. Everytime space is pressed, a new laser should be added to the list.

In the update function, move each laser and if it goes off the screen, remove it from its list. Loop through the player lasers and check if any hit the enemy ship. Loop through the enemy lasers and check if any hit the player ship.

**Bonus**: Add a health bar for the alien ship and the player.

**Bonus**: When the alien gets down to 50% health, make it shoot more lasers.

**Bonus**: Every time a laser hits its target, create a small explosion.

**Bonus**: Make the enemy ship or player ship explode when it is destroyed.
