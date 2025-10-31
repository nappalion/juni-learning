### PYGAME SETUP

In this course, we will continue our study of **Python**, the programming language. However, instead of using Python with Turtle, in this course we are going to be using **PyGame**, which allows us to build even richer games in Python with custom images and sounds.

For our PyGame projects, we are going to use an application called **Mu** to write and run our code. Have the student download it from [https://codewith.mu](https://codewith.mu/) and open the application.

- **Instructor Note**: Make sure you also download Mu yourself so that you are familiar how to create, save, and run projects in Mu.
- On Mac, the security settings may be set up such that the computer won't let you open software from unidentified developers. To update this setting, open System Preferences -> Security & Privacy -> the student should click the lock at the bottom left corner and type in their computer password -> click the radio button to allow apps downloaded from App Store and identified developers.

When the student opens the application, a new folder called `mu_code`should be automatically created with folders for music, sounds, fonts, and images.

- **Instructor Note**: It's extremely important that the student understands where their code is being saved on their computer. Work with them to navigate their file hierarchy to make sure they understand where the `mu_code` folder is located. Move the folder into an easily accessible location on their computer. As long as these four folders are in the same directory as their Python files, everything should work!

As mentioned, for our Pygame projects, we'll need specific image, sounds, and music files, which we are going to provide. Have the student download this zip file from <https://static.junilearning.com/pygame/assets.zip>.

- Have the student unzip the zip file.
- Once the file is unzipped, have the student open the assets file and move the images, sounds, and music folders into their `mu_code`folder. They can replace any existing blank folders.

Now, we can create our first PyGame file! Have the student create and save an empty file named `alien.py` in their `mu_code` folder. This is where we will write our code to introduce our first concept in PyGame, Actors!

Note that in order for PyGame code to run correctly, *Mu must be in PyGame mode*. The mode is set by clicking on the Mode button in the top left corner of the window.

**Instructor Note**: Here is a backup option in case your student runs into issues with the Mu installation:

1\. Share your screen with the student and give them remote control to use your installation of Mu.\
2\. Try using PyCharm:

- Download [PyCharm](https://www.jetbrains.com/pycharm/download/)
- Run `pip install pgzero` in the PyCharm terminal
- Ensure that you call `import pgzrun` at the top of the file and `pgzrun.go()` at the bottom (PyGame Zero is the "flavor" of PyGame we use in this course)
- Ensure the required images are stored in a folder called "images" and the required sounds are stored in a folder called "sounds"

### ACTORS

When we create a game, one of the first things we should do is set the width and height of the screen. Let's set the size of the window using two special variables for the width and the height.

- Have the student type `WIDTH = 400` and `HEIGHT = 300` at the top of their program. This sets the width and height of the pygame window in pixels.The variable names must be capitalized otherwise Pygame Zero will not use them to set the width and height of the screen.

There's an important computer science concept we need to learn in order to make better games. An **object** is a simple representation of something in the real world. Objects allow us to have a group of data and functions stored under a single variable name. We have used objects in Python before; for example, a turtle is an object. It has data representing its location on the screen and its color. It also has functions that move it forward, set its color, and rotate it. The turtle object also loosely represents a real world turtle because both can move forward, rotate, move backward, etc!

An important object we will need to make good games is the **Actor**. Actors are what we will use to create players, enemies, and collectables in our games. An Actor has data for the x, y position and its image. Actors also have functions that can cause it to move or check if it is touching another actor. When we create an actor, we need to specify what image we want our Actor to have.

- Have the student type `alien = Actor('alien')`. This creates an actor named alien which will have the alien image.

In order for us to see the actor, we need to draw it on the screen using the `draw()` function. This function gets *automatically* called many times per second by PyGame (this is why our code does not have to call it!) and will display whatever we tell it to.

- Have the student type `def draw(): alien.draw()`. Then go ahead and run the code.

To make our game more interesting, let's make the alien move. In order to make things move in our game, we will need an `update()` function. Like the draw function, this function also *automatically* runs many times per second in PyGame. Let's add an update function that moves the alien to the right every time the game updates.

- Have the student type `def update(): alien.x += 5`. Then run the code.

Oh no! It looks like each time we drew the alien image, we just drew it over top of the old one. We need to clear the old drawings each time we draw a new one.

- Have the student add `screen.clear()` to their draw function before they draw the alien.
- In most projects, we will want to clear the screen first in our draw function.

Have the student experiment with different speeds. What if the speed is negative? What if we change the y coordinate instead of the x? What if we change both?

### PYG1 PROJECT 1: RAINBOW FILL

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg1_rainbow_fill.py>

**Instructor Note**: Throughout this course, the solution links are provided to you as `.py` files. We recommend downloading these and then opening them in Mu to view.

Show the student the final solution. What actor/actors will we need in this project? What happens in the update function? What happens in the draw function?

**Instructor Note**: Your student should already know how to generate random numbers using `random.randint()`, but if they did not previously take Python Level 1: Graphics Superstar, you should introduce that topic here.

### POSITION KEYWORDS

Going back to our alien project, let's make the alien loop back to the left side of the screen whenever she passes the right edge. Using our variable for the width of the screen that we created earlier, we can check if the alien moves past the edge of the screen and wrap her back around to the left side.

- Have the student add `if alien.x > WIDTH: alien.x = 0` to their update function

Sometimes in our games, we will want to have very precise control over exactly where an actor is located. **Position Keywords** give us an easy way to control the exact position of an actor. For example, let's place the bottom left corner of the alien at the bottom left corner of the screen when the program starts.

- Have your student add `alien.bottomleft=(0,HEIGHT)` on the line after we created the alien. This will set the bottom left corner of the alien to the bottom left corner of the screen when the game starts.

There are keywords for the corners, sides, and center of every actor. Those keywords are: `topleft`, `topright`, `bottomleft`, `bottomright`, `midtop`, `midleft`, `midright`, `midbottom`, and `center`. Have the student experiment with these different keywords by starting the alien in different positions of the screen. Make sure that the student understands that the (0,0) point is in the top left corner of the screen and that the y coordinate increases as you move down the canvas.

Now, using what we have learned about position keywords, let's improve the part of the code that loops the alien around the screen. Instead of checking when the center of the alien goes past the right of the screen, let's wait for her whole body to pass the right side of the screen. Let's also make her appear smoothly from the left hand side.

- Have the student change the if statement to check `if alien.left > WIDTH`
- Then, inside the if statement, have the student set `alien.right = 0`

### GLOBAL VARIABLES

A **global** variable is any variable created outside of a function. We may need to use global variables in some of our games if we have changing values in our update or draw functions. Let's create a global variable for the `xspeed` of the alien that changes direction when the alien reaches the right edge of the screen.

- Have the student write `xspeed = 5` near where they created the alien actor. This defines a global `xspeed` variable that we can access and change in our update function.
- Next, have your student use the `xspeed` variable to update the position of the alien in the update function.

Now, instead of moving the alien back to the left side of the screen when it hits the right wall, let's make it "bounce" off of the wall. First, since we will be changing the value of the global `xspeed` variable, we need to add a line of code to the beginning of our update method that lets Python know that we are going to be changing the value of a global variable in this function.

- Have the student type `global xspeed` at the top of their update function. This lets python know that we want to change the global value of the `xspeed` variable, rather than create a local `xspeed`variable.
- Now, have the student change their conditional to set the `xspeed` to -5 when the alien's right side reaches the right side of the screen.

### PYG1 PROJECT 2: BOUNCING ALIEN

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg1_bouncing_alien.py>

Show the student the final solution. How can we make the alien change directions when she hits a wall? We need conditionals that check when the alien goes offscreen and set the correct values for the `xspeed` and `yspeed` variables.

**Bonus**: start the alien in a random position on the screen when the program starts.

**Bonus**: increase the speed of the alien each time she hits a wall.

### PYG1 PROJECT 3: WANDERING BALL

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg1_wandering_ball.py>

Create the Actor for the ball and set its position to the center of the screen.

Create global variables for the `xspeed` and `yspeed`.

Define a function `resetBall()` that moves the ball to the center of the screen and gives it a random xspeed and yspeed.

Define the update method. It should move the ball by xspeed and yspeed and then call the resetBall function if the ball goes offscreen.

**Challenge**: modify your program so that it is not possible for the ball to have an xspeed or yspeed of zero.
