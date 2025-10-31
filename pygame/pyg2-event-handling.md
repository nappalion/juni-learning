### KEYBOARD EVENT HANDLING

Do you know what an event listener is? We use event listeners to only do something in our code if a specific event happens, for example, the user presses a specific key or clicks a button.

- Have the student define width and height variables for the screen and create an alien actor.

We can check if the user pressed a certain key and have our program respond accordingly. To do so, we can use the `on_key_down(key)` function which is called whenever a key is pressed.

- Have the student make the alien move to the right when any key is pressed.

What if we only want the alien to move right when the right arrow key is pressed? The key parameter stores which key the user pressed. Let's make our alien move to the right whenever we press the right arrow key. We can do so by using `if (key == keys.RIGHT)`.

- Have the student modify their code so that the alien only moves right when the right arrow key is pressed.

The `on_key_down()` function is only called when the user first presses the key, so if we want the alien to move when we hold down the right arrow key, we'll need to continuously check if that key is pressed. What functions have we talked about so far that are continuously called? Show the student how to check if the right arrow key is pressed in the `update()` function by using `if (keyboard.right)`.

We can also change the direction that an actor faces. Show the student how to make the alien upside-down when the "w" key is pressed with `alien.angle = 180`.

- Have the student make the alien turn right-side-up when the "s" key is pressed.

We can also change an actor's direction by some amount (rather than just setting their direction to a set amount). Show the student how to turn the alien left by 5 degrees when the "a" key is pressed with `alien.angle += 5`.

- Have the student make the alien turn right by 5 degrees when the "d" key is pressed

In Pygame, we can also check if a key has been released with the function `on_key_up(key)`. The `key` parameter returns which key was released.

- Have the student make the alien move up by 10 whenever the space key is released.

### PYG2 PROJECT 1: ARROW POINT

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg2_arrow_point.py>

Show the student the final solution. What actor/actors will we need in this project? What happens when different keys are pressed?

Let your student work on this project more independently.

### MOUSE EVENT HANDLING

We can check when the user clicks on something in our game. To do so, we can use the `on_mouse_down(pos, button)` function that's called whenever the user presses the mouse button.

- Have the student change the alien's image to a hurt alien whenever the mouse button is pressed by using `alien.image = "alien_hurt"`

What if we only want the program to do something when the alien is clicked? The `pos` parameter of the `on_mouse_down()` function is a tuple that contains the x coordinate and y coordinate of the mouse's current position on the screen. We can use the `alien.collidepoint(pos)` function inside our `on_mouse_down(pos, button)` function to check if the user clicked on the alien.

- Have the student change their code so that the alien looks hurt only when the user clicks on the alien.

We can also check whether the user left-clicked or right-clicked on the alien. The `button` parameter returns which button on the mouse was pressed. We can check if the user left-clicked by using `button == mouse.LEFT`.

- Have the student modify their code so that the alien looks hurt only when the user left-clicks on the alien.

Let's make our alien make a sound whenever it's pressed! Show the student how to make the alien make a sound whenever it's pressed by using `sounds.eep.play()`. Note that `eep` is the name of our sound file, and if you pass a number n into `play()`, it will play the sound n+1 times.

Right now, the alien remains hurt after we've clicked on it once. Let's modify our code so that the alien only looks hurt when the mouse button is down and looks normal when the mouse button is released. To do this, we can use the `on_mouse_up()` function which is called whenever the mouse button is up.

- Have the student change the image of the alien to "alien" whenever the mouse button is up.

Let's change our code so that the alien continuously follows the mouse. We can use the function `on_mouse_move(pos)` which is called whenever the mouse moves on the screen. Show the student how to get the mouse's x and y coordinates by using `mouse_x, mouse_y = pos`.

- Have the student set the x and y coordinates of the alien to be the same as the x and y coordinates of the mouse.

### PYG2 PROJECT 2: APPLE COLLECTOR

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg2_apple_collector.py>

Create the apple actor at a random position on the screen.

Define the event listening function, which will detect when the mouse is clicked, and if the click was on the apple, move the apple to a new random position.

### PYG2 PROJECT 3: ART BOX

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg2_art_box.py>

Show the student the final solution. How many different colors can the box be?

In order to drag an object, the mouse button is being held down over the box while the mouse is moving. How can we check this? We can use a global variable `box_grab` that's set to `True` if the mouse is down and on the box, `False` otherwise. In our `on_mouse_move()` function, the box will only move to the position of the mouse if box_grab is true.

Whenever the "a" or "d" keys are pressed, we'll need to change the box's image so that it looks like the box is changing color. We can store the names of the images in a list, and we can use an index variable that keeps track of the current color image of the box. When the "a" and "d" keys are pressed, we can decrease and increase the index respectively. How can we make sure the index stays within bounds?

### PYG2 SUPPLEMENTAL PROJECT 1: ODD SQUARE OUT

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg2_odd_square_out.py>

Multiple different actors can use the same image. Create each red square actor using the "red" image and store all of them in a list.

Notice how it looks like the relative order of the squares changes every time the user clicks the blue square but the positions of the squares themselves seem fixed. How can we achieve this? We can choose one of the red squares randomly to swap positions with our blue square. In order to do so, we'll first need to create a temporary variable `tempx` to store the x coordinate of the blue square to ensure the position of the blue square isn't lost. Then, set the blue square's x coordinate to that of the chosen red square, and set the chosen red square's x coordinate to tempx.

MEDIUM

### PYG2 SUPPLEMENTAL PROJECT 2: 100 METER DASH

SOLUTION LINK :<https://static.junilearning.com/pygame/pyg2_100_meter_dash.py>

Create a game where every time the left or right arrow keys are pressed, the runner actor alternates between the "runner-1" and "runner-2" images and moves slightly to the right. Use conditionals to check if the runner moves past the right side of the screen. If so, move the runner back to the left side of the screen.

Hint: In your event listener function, you can use conditionals to check if runner.image is equal to "runner-1" or "runner-2" and change the image depending on its current value.
