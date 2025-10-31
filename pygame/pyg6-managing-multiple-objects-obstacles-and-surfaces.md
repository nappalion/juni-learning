### PLATFORMS

**Reference Code**: <https://static.junilearning.com/pygame/pyg6_platform.py>

A major addition that we might want to add to our games are platforms! Next, we will learn how to add platforms that the player can stand and jump on. We will use ZRects to make platforms in our games.

First, let's create a platform for the floor of our game.

- Create a ZRect object named floor near the bottom of the screen that covers the whole width of the screen and is 20 pixels tall with `floor = ZRect((0,HEIGHT-20),(WIDTH,20))`.
- Add a draw method that draws the floor with a white color. This can be done with: `screen.draw.filled_rect(floor, (255,255,255))`

Now that we have a platform, let's create an alien actor that can jump around on the platform.

- Create an alien actor and position it in the middle of the screen when the game starts.
- Give the alien dynamic attributes for the xspeed and yspeed.

Next, let's set up the physics and the update method.

- Create global `GRAVITY` and `FRICTION` variables.
- Define an update function.
- Inside of the function body, apply gravity and friction. For best results, only apply friction to the xspeed.
- Update the alien's position based on it's xspeed and yspeed.
- Run the program. The alien should fall through the platform and off the bottom of the screen.

Now, we will make the alien stay on top of the platform instead of falling through! How could we check if the alien is on a platform? What should we do when the alien is standing on top of the platform?

- Have the student write in their update method: `if alien.colliderect(floor): alien.bottom = floor.top; alien.yspeed = 0.` This will set the alien on top of the platform and reset the yspeed of the alien when she is touching the platform.
- **Instructor Note**: When we only have one platform, this simple collision condition works for platform collision checking. Later, when we introduce multiple platforms, we will discuss the problems with this condition and how to improve it.

Now that we have a working platform, let's allow the player to control the alien! When the player presses left or right on the keyboard, let's change the xspeed of the alien. When the player presses space, let's make the alien jump!

- In the update method, have the student type `if keyboard.left: alien.xspeed -= 3` and `if keyboard.right: alien.xspeed += 3`. This will accelerate the alien to the left or right when the left or right arrow keys are pressed.
- Add another conditional to check if the space key was pressed. If so, set the `yspeed` of the alien to `-10`. This will make the alien jump every time the space key is pressed.

Now, we have a problem! The player can make the alien jump anytime even when she is in the air. Let's fix this by giving the alien a dynamic attribute that keeps track of whether or not she is in the air.

- After the student created the alien, write `alien.onground = False`. This will create a dynamic attribute that keeps track of whether or not the alien is on the ground.

Where do we need to use this `onground` attribute in the code? We need to change our jump condition to check if the alien is on the ground and we need to set the variable correctly when we check for a platform collision.

- Modify the code to make the alien jump. Write `if keyboard.space and alien.onground: alien.yspeed = -10; alien.onground = False`. We want to set the `onground` attribute to `False` here because the alien has just started jumping and is no longer on the ground.
- Modify your platform collision conditional to also set `alien.onground = True`. This will set the onground variable to true when the alien is standing on the platform.
- Test your program and make sure that the alien can no longer jump in mid-air.

### MOVING PLATFORMS

In our games, we might want to make some or all of our platforms move. We can make this happen by adding an xspeed and yspeed dynamic attribute to the platform. And then moving the platform using the xspeed and yspeed in the update method.

- First, make the floor platform less wide by changing the width of the platform to `200` pixels.
- Set the `xspeed` of the floor to `2`.
- In the update method, write `floor.x += floor.xspeed`. This will move the platform to the right.
- Run your program. The platform should move until it goes offscreen to the right.

Whoops! The platform just keeps going off to the right. We can fix this by setting dynamic attributes for the `leftlimit` and `rightlimit` of the platform. Similar to how we have made balls bounce off the walls in the past, we can make the platform bounce between the leftlimit and rightlimit.

- Have the student write `floor.leftlimit = 0` and `floor.rightlimit = WIDTH`. This will create dynamic attributes for the platform's left and right boundaries that line up with the left and right sides of the screen.
- In the update method, add a section to bounce the platforms. We can bounce the platforms in a very similar way to how we bounced balls off of the walls in previous projects.
- Have the student type `if floor.right > floor.rightlimit: floor.right = floor.rightlimit; floor.xspeed = -floor.xspeed`. This will reverse the speed of the platform when it goes outside of it's boundary and it will set the platform back inside of the boundaries.
- Add another conditional to check if the platform goes past the left limit. Experiment by changing the leftlimit and rightlimit of the platform. Make the platform stay on the right side of the screen. Make the platform stay in the middle third of the screen.

We also might want to have platforms that move up and down or even diagonally, so add `yspeed`, `toplimit`, and `bottomlimit` dynamic attributes to the platform.

- Make the platform move straight up and down. Make it move diagonally. Test the code to make sure that the platform bounces properly in all directions.

### PYG6 PROJECT 1: STAY ON THE PLATFORM

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg6_stay_on_the_platform.py>

Create a platform with dynamic attributes for the `xspeed`, `yspeed`, `leftlimit`, `rightlimit`, `toplimit`, and `bottomlimit`.

Make an alien actor with dynamic attributes for `xspeed`, `yspeed`, and `onground`.

Define an update method to do all of the following:

- Apply gravity and friction
- Check if any keys were pressed and change the xspeed, yspeed, and onground variables accordingly
- Move the alien based on its speed
- Move the platform and make it bounce off of its limits
- Check for platform collision. If the alien is touching the platform, set the yspeed to zero, put the alien on top of the platform, and set the onground variable to `True`.

Define a draw method to draw the alien, platform, and score in the top left corner.

In the update method, increase the speed of the platform every time the update method is called.

Create a global variable named `lose` and set it to `False`. This variable will keep track of whether the game is over or not.

Create a global variable called `score` and set it to zero.

Modify your draw method to check if the game is over. If so, only write the score and the words "Game Over" on the screen. If the game is not over, draw alien, platform, and score on the screen.

Declare the score and lose variables as global at the beginning of the update method. Wrap all of the code that we have written so far in the update method in a condition, so that the code will only run if the game is not over.

Add a conditional to your update method that checks if the player has fallen off of the bottom of the screen. If so, set `lose` to `True`.

Make sure to increment the score in the update method.

**Bonus**: Shrink the platform over time using `floor.inflate_ip(-0.1,0)`. The `inflate_ip` function changes the width and height of a rectangle by the given parameters.

### MULTIPLE PLATFORMS

**Reference Code**: <https://static.junilearning.com/pygame/pyg6_multiple_platforms.py>

In our games, we will likely want to have more than one platform. How could we store multiple platforms?

- Create an empty list called `platforms`. We will use this list to store all of the platforms in our game.

We will need to create each platform by hand. To start with lets create a `floor` platform and two smaller platforms above the floor called `platform1` and `platform2`. Add all three platforms to the platforms list.

Define the draw method. It should loop through the list of platforms and draw each one to the screen.

Just like we did before, add in the necessary code to create an alien actor that can move and jump when it is on the ground.

Now let's add the code to make the platforms work! We need to loop through our list of platforms and check if the alien is touching any of them. If so, then we should set the alien's bottom to the top of the platform, set the alien's `yspeed` to zero, and set the `alien.onground` variable to `True`.

Test your code and make sure the alien can jump and land on top of all of the platforms. When we jump into the platform from the bottom, we snap to the top of the platform. How could we fix the platform collision to check when the alien is falling down towards the platform, not passing up through it?

- We could use the alien's `yspeed` to check if it is moving up or down. If the alien's yspeed is positive, then the alien is moving downward and we want it to stay on the platform.
- Change your platform collision condition to the following: `if alien.colliderect(p) and alien.yspeed >= 0`.
- Test your program. The alien should only stand on the platform when it is touching the platform and moving downward.

Another issue you might have noticed is that when the alien falls off of the platform, it can jump in midair. This is because when we only set the onground variable to false when the alien jumps. How can we fix this?

- Before the loop to check if the alien is standing on a platform, just set the `onground` variable to `False`. It will get set back to `True` in the loop if the alien is standing on any platforms.

Create another platform and add it to the list. We are going to make this platform move.

What dynamic attribute do we need to make our platform move?

- We can add xspeed and yspeed dynamic attributes to our platforms! Add these attributes to every platform, not just the platforms that we want to move.
- After the platform list is created, have the student type `for p in platforms: p.xspeed = 0; p.yspeed = 0`. This will loop through all of our platforms and give each platform a default xspeed and yspeed of zero.
- After the loop, manually set the xspeed and yspeed of any moving platforms with `platform1.xspeed = 3`, `platform2.yspeed = -3`, etc.

Now that all of our platforms have an xspeed and yspeed, let's add a section to our update method to move each platform based on its xspeed and yspeed.

- Have the student try to come up with the code to move the platforms on their own.
- Run the code. At this point the platforms should move until they go offscreen.

Now, instead of letting the platform continue off of the screen, let's make the platforms bounce off of the sides of the screen. When we learned about a single moving platform, how did we make the single platform stay in a certain area?

- Let's create `rightlimit`, `leftlimit`, `toplimitbottomlimit`dynamic attributes for each of the platforms. We should give all of our platforms these attributes, not just the ones we want to move.
- We could start by making all of the limits of the platforms the edges of the screen.
- In the same loop that gives each platform an xspeed and yspeed, have the student add: `p.leftlimit = 0`, `p.rightlimit = WIDTH`, `p.toplimit = 0`, `p.bottomlimit = HEIGHT`. This will set default values for each of the platform limits to the edges of the screen.
- Now, in the update method, in the same loop that moves each platform, also make each platform bounce within its limits.
- When you run your program now, the platforms should bounce off the walls of the screen. What would you change if you wanted platform1 to only stay on the left side of the screen?
- Make platform1 stay in the top half of the screen.

Create one more smaller platform that moves diagonally and stays in the top third of the screen.

Play your game and test your code by jumping on all of your platforms.

**Instructor Note**: Your student now has everything they need to make a platforming game, but as you test with your student, you may notice that platform collision is still a bit strange. If an alien reaches the peak of its jump and it is touching a platform with any part of its body, it will snap to the top of the platform. Even if just the top pixel of the alien touches the bottom pixel of the platform. You can fix this by adding one more condition to the platform collision check: `if alien.colliderect(p) and alien.yspeed >= 0 and alien.bottom <= p.bottom`. This will only put the alien on the platform if the alien's feet are above the bottom of the platform. This works fairly well as long as the platforms are not too tall and the alien is not falling too fast. You could also try to brainstorm a better platform collision check with your student.

### PYG6 PROJECT 2: PLATFORMER GAME

PROJECT LINK:<https://static.junilearning.com/pygame/pyg6_platformer_game.py>

Sketch out a level design with your student either through zoom annotation or at [https://aggie.io](https://aggie.io/). This website will let you collaboratively work on a design with your student and then save it so you can reference the design later. The level should include at least 8 platforms, at least 1 moving platform, a starting place for the alien, and a diamond.

Create a list of ZRects with all of the platforms to be used in the game.

Define the draw function next and run your program to check that all of your platforms are in the correct place.

Set up the dynamic attributes necessary to make some of your platforms move.

Define the update function to move the platforms and make them stay within their limits.

Add all of the necessary code to create an alien actor that can move around and jump on the platforms. Make the alien go back to the beginning if it falls off the screen.

Add a diamond actor to your game using the `"diamond_s"` image. Set the diamond to the correct position.

Create a global `gameOver` variable and set it to `False`.

Add the necessary code to properly set the gameOver variable, hide the diamond, and show the words "Game Over" when the alien collects the diamond.

**Bonus**: Prevent the alien from going offscreen to the left or the right.

**Bonus**: Add a lives variable. Each time the alien falls off the screen, subtract one from the number of lives. When the alien runs out of lives, write "Game Over" on the screen.

**Bonus**: Add rock actors that fall from the top of the screen and reset the alien back to the start if it gets hit by a rock.

### PYG6 PROJECT 3: FALLING JUMP

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg6_falling_jump.py>

Discuss with your student how they can create each falling platform. What dynamic attributes will each platform need? In this game, each platform will only need a `yspeed` and a color stored as an `(r,g,b)` tuple.

Create an empty list for the platforms. Write a loop that creates 10 randomly located ZRects for the platforms. Give each ZRect dynamic attributes for the `yspeed` and the `color`. Then, append each ZRect to the list.

Define a draw function to show all of the platforms on the screen.

Add all necessary code to create an alien actor that can move to the left and right and falls down due to gravity.

Add the code needed to make the platforms move and go back to the top if they go below the screen.

Add the code to make the alien "bounce" whenever it lands on a platform.

Create a global `gameOver` variable and set it to `False`.

Add the necessary code to show "Game Over" on the screen and make the game stop moving when the game is over.

**Bonus**: Keep track of how long the player stays alive and show the final score on the screen when the game ends.
