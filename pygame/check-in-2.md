### CHECK-IN #2: GRAVITY

**Gravity-setup**: You have been provided a Bigfoot game starter file. Walk through the code with the student. Identify what each part of the code does. Run the game and use the arrows to move bigfoot left and right.

**Gravity-1**: What global variables and dynamic attributes should we create in our games to add gravity?

- **Instructor Note**: A global `gravity` variable and a `yspeed`dynamic attribute for the actor (`xspeed` is optional).

**Gravity-2**: Add the global `gravity` variable and the `yspeed` dynamic attribute to the provided bigfoot jump game.

**Gravity-3**: Modify the code in the update function to make gravity affect bigfoot.

**Gravity-4**: Add the necessary code to the update function to make bigfoot stop instead of falling through the floor.

**Gravity-5**: Add an event listener so that whenever the up arrow key is pressed, bigfoot will jump.

### CHECK-IN #2: FRICTION

**Friction-setup**: You have been provided a shuffleboard starter game. Your goal is to add friction to the game so that the puck stops right in the center of the bullseye. Read through the starter code and run the program.

**Friction-1**: Create the necessary global variable/variables to add friction to the game.

- **Instructor Note**: Don't worry too much about the value of the friction variable now, as the student will have the chance to tweak that value later.

**Friction-2**: Modify the update function to apply friction to the puck.

**Friction-3**: Modify the value of the `friction` variable so that the puck slows down and stops right in the center of the bullseye.

- **Instructor Note**: The friction value should be around `0.967`.

### CHECK-IN #2: SINGLE PLATFORMS

**Platforms-1**: How can we add a platform to a game? What object in the computer can we use to represent a platform?

**Platforms-2**: In the bigfoot game from earlier in the check-in, create a platform that is 200 pixels wide and 20 pixels tall. Put it in the middle of the screen. Make sure to draw the platform so you can see it!

**Platforms-3, 4**: Add the necessary code to allow bigfoot to jump up and stand on top of the platform.

- **Things to Look for**: Can the student write a conditional to check if bigfoot is on top of the platform? Does the student know to set the position of the bottom of the bigfoot to the top of the platform and set the `yspeed` of the bigfoot to 0?

**Platforms-5**: Add the necessary code to make the platform move horizontally across the screen. Make the platform bounce when it hits a wall.

- **Things to Look for**: Does the student know to add dynamic xspeed attribute to the platform zrect? Does the student know how to check if the platform reaches the edge of the screen to make it bounce?

### CHECK-IN #2: MANY PLATFORMS

**Many-1**: If we want to make a game with many platforms, how can we store all of them?

**Many-setup**: We are going to make a copy of your bigfoot game. In this copy, we are going to create many platforms instead of just the one.

- **Instructor Note**: Feel free to make the copy of the bigfoot game file for the student. Copying the file is not part of the check-in.

**Many-2**: Create a list that stores 10 randomly sized, located, and colored platforms. Give each platform a random color by creating a color dynamic attribute.

**Many-3**: Change the draw function to draw all of the platforms to the screen using the random color attribute of each platform.

**Many-4**: Change your update function to allow the bigfoot to stand on any of the platforms in the list.

### CHECK-IN #2: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://static.junilearning.com/pygame/check_in_2_additional_practice_solution.py>

**Instructions**: Modify either of the bigfoot games so that whenever you press the "f" key, the gravity flips upside down. Make sure that bigfoot does not fly out of the top of the box when gravity is reversed.You can also flip bigfoot upside with `bigfoot.angle = 180`.

**Bonus**: Make the platforms work in reversed gravity.
