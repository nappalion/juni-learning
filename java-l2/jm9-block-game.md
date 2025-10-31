### JM9 PROJECT 1: DISCO FLOOR

SOLUTION LINK :<https://static.junilearning.com/java2/jm9-disco-floor.java>

Explain to the student that we are going to create a 20x20 grid, where over time we continuously fill a random square in the grid with a random color.

In order to represent each square, we are going to create a `Block` class. What instance variables and methods might we want to include in this class? Have the student create the `Block` class with instance variables for the row, column, and color, a constructor, and getters and setters for the instance variables.

Now, create our `DiscoFloor` applet. Which big concept(s) are we going to have to use in this applet: click handlers, key listeners, or threading? We only need to use threading here. Have the student adapt one of their previous files to set up the template to get started, or use this [template code file](https://static.junilearning.com/java2/jm8-thread-starter.java).

The important global variable we need to make is what will represent our 20x20 grid. What data structure should we use? We want to use a 2D array of Blocks! This way, we can store which Block exists where in the grid. Have the student initialize this variable. It's important to understand that at first, every element in this grid is set to `null` because no Block exists in that element yet.

Have the student write the `run()` method to create **only one Block object** to start. Remember, we have to construct the Block object with a random color, row index, and column index, and we have to update our `grid` to place the Block into the appropriate position.

Remember that the `Math.random()` method returns a double between 0.0 and 1.0. Note that when your student is generating variables that contain random numbers, they will have to cast the variable as an `int` after multiplying the random double by the maximum value.

Now, have the student write the `paint()` method, which much iterate through the `grid` and draw a square with the correct color (the example is 10 pixels wide per square) anytime a Block exists inside the `grid`. You may have to show the student how to use the condition `if (b != null)` to check if a given element points to a Block.

Test and debug the code until we have a square being drawn with random size and position on the canvas every time we run the applet.

Have the student modify the code to now add 100 random squares to the grid, and then to add random squares to the grid for forever!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM9 PROJECT 2: FALLING BLOCKS

SOLUTION LINK :<https://static.junilearning.com/java2/jm9-falling-blocks.java>

Explain to the student that we are now going to modify our Disco Floor so that instead of the Blocks randomly appearing in the grid, they always start at the top and drop down until they either hit the bottom of the grid or until there is another Block below it. (Or even better, share your screen and demo the applet.)

Have the student create a `FallingBlocks` applet and start with the code we wrote in `DiscoFloor`.

Let's discuss what we will have to modify in our code first, focusing on making **only one Block fall**. Let the student lead the discussion. Realize that the only method we need to change is `run()`, because the `paint()` method will continue to work as long as the `grid` is filled in correctly.

First, have the student start with creating the Block. The only change we need to make is that the Block should always start at the top, i.e. row = 0.

Now, we need to continuously make the Block fall until it either hits the bottom of the grid or until there is another Block below it. Guide the student to understand that we need a `while (true)` loop, which on each iteration, first checks if the Block is at the bottom of the grid by checking the current row index, then checks if there is another Block below by checking whether that element in `grid` is `null`, and otherwise moves the Block down in the `grid` by one row. Remember that when we move the Block down, we have to set the element it used to be at to `null`. Also, at the end of each iteration, we should update our current row index and sleep for a short period so that the animation is visible.

Test and debug the code until we have a square falling down to the bottom of a random column every time we run the applet.

Have the student modify the code to now add 100 falling squares to the grid, and then to add falling squares to the grid for forever!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM9 PROJECT 3: BLOCK GAME

SOLUTION LINK :<https://static.junilearning.com/java2/jm9-block-game.java>

Explain to the student that we are now going to modify our Falling Blocks applet so that while the Blocks are dropping, they can be moved left and right with our arrow keys.

Have the student create a `BlockGame` applet and start with the code we wrote in `FallingBlocks`. Add the pieces we need to implement key listening: modify the class header to also `implement KeyListener`, update our `init()` method, and add our three key listening methods.

Let's discuss what we will have to modify in our code first. We will have to write a `keyPressed()` method that moves the column the Block is in when the left and right arrow keys are pressed. However, importantly, this also means that we cannot rely on the local row and column index variables inside of `run()` anymore, because they may be changing!

How can we solve this? We will make the current Block another global variable, and instead of relying on the local row and column index variables inside of `run()`, when we need to access the current row and column, we will use the getter methods on the current Block.

Have the student first write the `keyPressed()` method. This should be fairly straightforward since we already know how to move the Block down a row; we simply have to move the Block to the left by one column or to the right by one column instead. However, we do have to remember that we can only allow the Block to be moved to the left if it still has room to go left, and if there is not already another Block to its left. Similarly, we can only allow the Block to be moved to the right if it still has room to go right, and if there is not already another Block to its right. Remember to use the setter whenever the current Block's column is updated.

Now, have the student modify their `run()` method so that it is using a `currBlock`global variable and always referencing and updating the row and column indices for this object. Note that because we are doing this, we no longer have to manually increment the column index at the end of each iteration.

Test and debug the code until we are able to control each square that is falling down to the bottom when we run our applet!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
