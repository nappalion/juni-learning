### ZRECT CLASS

As we have discussed previously, an object is when we take something in the real world, simplify it, and represent it in the computer. We have already learned about one type of object, the Actor! An actor represents a real-life person or thing that can move around and "act." An actor has data representing its x and y position and angle and a function to draw itself on the screen.

Another important Pygame object is the **ZRect**. It is an object that represents a rectangle. A ZRect has data representing its x and y positions, width, and height. It also has functions that can be used to check if two ZRects are touching. ZRect objects are super useful for drawing rectangles in our games, or for checking if actors are in certain parts of the screen.

- Have the student define the `WIDTH` and `HEIGHT` of the screen.
- Have the student write `box = ZRect((100,100),(50,50))`. This creates a ZRect object named box with its top left corner at (100,100) and a width and height of 50.

Now that we have a ZRect, we may want to draw it on the screen. Note that we don't always want to draw our ZRect objects to the screen, but sometimes it can be helpful for debugging. What function will we need to define in order to draw the rectangle?

- Have the student define a draw function and in the definition write `screen.draw.rect(box,(255,0,0))`. This will draw our box on the screen with a red color.

The second input to the `screen.draw.rect()` function is an (r,g,b) tuple. A tuple is just a group of values enclosed in parentheses. Just like in Python Level 1, the r, g, and b values represent the amount of red, green, and blue contributions to the color. Let's practice drawing the box with different colors.

- Can you make the box Blue? Purple? Orange? White?
- **Instructor Note**: The values for a white color are (255,255,255).

Practice creating rectangles in specific parts of the screen. Make a ZRect that completely covers the entire screen. Make a ZRect that covers only the left half of the screen (regardless of what `WIDTH` is set to). Keep doing examples until your student is comfortable creating and drawing ZRect objects.

Just like with actors, we can reposition ZRect objects after we create them using the same position keywords that we use with actors (`topleft`, `topright`, `bottomleft`, `bottomright`, `midtop`, `midleft`, `midright`, `midbottom`, and `center`).

- Add an event listener to your program so that every time the space key is pressed, the ZRect moves to a new random position.
- Have the student type `box.center = random.randint(0,WIDTH),random.randint(0,HEIGHT)` in their event listener function.

### PYG3 PROJECT 1: ZRECT ART

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg3_zrect_art.py>

Create the empty list to store the ZRects.

Create a for loop that repeats 10 times. Inside of the loop, create a ZRect with a random location and size and append it to the list.

Define the draw function. Inside of the function, loop through the list of ZRects and draw each one to the screen. Make sure to use random numbers between 0 and 255 for the r,g,b values for each box.

### COLLIDERECT AND CONTAINS

**Reference Code**: [https://static.junilearning.com/pygame/pyg3_zrect_art.py](https://static.junilearning.com/pygame/pyg3_colliderect.py)

Make a new project and create a ZRect called `randomBox` that has a width and height of 50 and appears in a random location on the screen.

- The student should be able to do this independently.

Let's make another ZRect called `middleBox` that sits at the center of the screen and has a width and height of 200.

ZRect objects make checking for collisions super easy. We can check if one rectangle is colliding with another by using the `colliderect()` function. Two rectangles are colliding if any part of either of the rectangles are overlapping.

In our draw function, let's add some conditionals that will draw randomBox to the screen with different colors depending on if it is touching the middleBox or not. If randomBox is touching middleBox, we will draw it with a blue color, and if it is not touching, we will draw it with a red color.

- In the `draw()` function, have the student type: `if middleBox.colliderect(randomBox): screen.draw.rect(randomBox,(0,0,255)); else: screen.draw.rect(randomBox,(255,0,0))`. This will use a blue color to draw the random box if it is colliding with the middle box and a red color otherwise.
- In the`draw()` function, also draw the middleBox ZRect. This will help us to see exactly what's happening with our code.
- Define an `on_mouse_down()` event listener that moves the randomBox to wherever the mouse was clicked. This will help us test the `colliderect()` function more easily.
- Run the program and move the randomBox around. What color will the randomBox be if it is overlapping the edge of the middleBox? What color will it be if it is created completely inside of the middleBox?

Another useful ZRect function to know is the `contains()` function. This function can tell us if a ZRect is fully contained within another ZRect. Let's modify our code from before so that instead of checking if the middleBox and randomBox ZRects are colliding, let's check if the middleBox ZRect contains the randomBox ZRect.

- Have the student modify the condition in their draw method to check `if middleBox.contains(random_box)`.
- Test the program again. How is the contains function different from the colliderect function?
- Now, what color will the random_box be if it gets created completely inside of the middleBox? What about if it is overlapping the edge of the middleBox?

We can use the `contains()` and `colliderect()` functions with ZRects and also with Actors! For instance to check if two actors are colliding, we could write `if actor1.colliderect(actor2)`.

### PYG3 PROJECT 2: LIGHT CONTROL

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg3_light_control.py>

Create the two actors. Put the bulb actor in the middle of the screen and put the battery actor in the top left corner.

Add an `on_mouse_move()` event listener that moves the battery to the mouse's position whenever the mouse is moved while the left mouse button is pressed.

Add an `update()` function that checks whether the two actors are colliding. If they are, set the bulb image to on, and if not, set the bulb image to off.

Create a `draw()` function that draws both the bulb and battery to the screen.

### DYNAMIC ATTRIBUTES

**Reference Code**: <https://static.junilearning.com/pygame/pyg3_dynamic_attributes.py>

Previously, when we needed to keep track of the speed of an actor, we used global variables. This was a good solution when we only had one or two actors that we needed to worry about. However, global variables become a problem when we have many actors in our project. If we had ten actors in a game and we needed two variables for each actor's `xspeed` and `yspeed`, that would give us a total of twenty variables that we would need to create and keep track of. Yikes!

Instead of global variables, we can give our actors **dynamic attributes**. These are variables that are tied to our actor objects.

- Create a ball actor.
- Have the student type `ball.xspeed = 10` at the top of the program, right after they created the ball. This will create a dynamic attribute for the xspeed of the ball.
- Have the student define an update function and type `ball.x += ball.xspeed`. This will move the ball across the screen by updating the x coordinate with the ball's xspeed.
- Create a draw function that draws the ball to the screen then run your program.
- Have the student add a yspeed attribute and use it to update the ball's y position in the update function.

In general, we want to use dynamic attributes when we have values like speed, number of lives, color, etc. that are specific to a single actor. We can continue to use global variables for general game information like score, timer, or isGameOver.

### PYG3 PROJECT 3: BEACH BALL CHASE

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg3_beach_ball_chase.py>

Create the ball actor. Set the x and y position to random values and create xspeed and yspeed attributes with random values.

In the update function, we need to do three things:

- Check the keyboard to see if the alien needs to move up, down, left, or right.
- Move the ball and make it bounce if it hits a wall.
- Check if the player collided with the ball. If so, add one to the score and move the ball to a random place.

Define the draw function. It should draw the ball, draw the alien, and display the score in the top left corner of the screen.

In the draw function, we can display the score with `screen.draw.text(score, (10,10))`. This will draw the value of the score variable at the x,y position 10,10.

**Instructor Note**: There are a lot of things that need to happen in the update function, so have your student define functions for the three main tasks (checking keyboard, moving balls, and checking for collision) and call these functions from the update function definition.

**Bonus**: Add code to prevent the player from moving the alien offscreen.

### PYG3 SUPPLEMENTAL PROJECT 1: ASTEROID DODGE

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg3_asteroid_dodge.py>
