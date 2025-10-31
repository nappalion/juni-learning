### GRS9 PROJECT 1: BUILD A SNOWMAN

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS8-Build-a-Snowman>

The goal of this project is to **show the student why function parameters are useful**. It does this by having them write multiple functions, all of which just draw different sized circles, then focuses their attention to how similar the functions are. Then, it will teach how writing a function with a parameter simplifies the code.

Talk with the student about what the necessary pieces of a snowman are. Help them come to the conclusion that the base will be 3 circles, each smaller than the last.

Explain to the student that they will be using functions in this project, and ask them to **draw the three circles by making three functions**, one for the big circle, one for the medium circle, and one for the small circle. Ensure that the student moves to the location for the circle outside of the function.

Once the student has formed a snowman with these functions, ask the student about the functions and what they notice about them. Ask them to name their similarities and differences.

Call the students attention to the fact that the only difference between the functions are the numbers we use. Explain that we can define a function with a **parameter**, which will allow us to plug in whatever value we want to use in the function, rather than needing to define a function for every specific value.

Help the student **write a draw circle function with a parameter**, use it to create the snowman, then have them delete the unnecessary code.

Finally, let the student **decorate the rest of the snowman** however they want. If they have lofty goals, assign decorating for homework!

Once they have finished, have your student answer the following questions:

- What is a function parameter? What are the benefits of using them?
- Where can you use a function parameter?
- How are function parameters similar to variables? How are they different?
- What is one feature you wish you could add to your snowman?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS9 PROJECT 2: MORE FUNCTIONS

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS8-More-Functions>

The goal of this project is for the student to **gain more practice with parameters in functions**, how they are defined and can be used. By the end of this project, they should have a fundamental understanding of parameters.

Have the student try to write a function `drawSquare(sideLength)` which draws a square with the `sideLength` that is inputted. It may be helpful to have them write the function without the parameter first.

Once they have the function written with the parameter, then have them call this function! They can try passing in different side lengths and see what happens.

Now, **have the student make the turtle draw ten different squares**, starting from a side length of 20 and going up by 5 each time.

Have the student try the same with `drawTriangle(sideLength)`, creating the function and then drawing ten different triangles, starting from a side length of 20 and going up by 5 each time.

Once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS9 PROJECT 3: POLKA DOTS

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS9-Polka-Dots#main.py>

The goal of this project is to combine event listeners with functions with parameters, by introducing the `onclick()` command. This gives them another way they can incorporate interactivity into their code. In this project, students will create a project that draws randomly sized and colored circles where the user clicks on the screen.

**Note:** For this project the goto(0,0) command is very important, or the `onclick` function may not respond accurately.

Have the student look at the gif, and play around with the finished project. Ask them what is different about this project than in the past. They should come to the conclusion that in this project, a function is called every time we click on the screen.

Explain that this project uses the `screen.onclick()` command, which works just like the `screen.onkey()` command we saw previously.

Ask the student **where parameters will come into play in this project**. Help them realize that we need to interact with the coordinates of the point that the user clicks on, in order to draw a circle at that point. The onclick function will do this for us!

Help the student create a function called `move(x,y)` that moves the turtle to the spot the user clicks on.

If not done so already, ask the student to set up the turtle screen. Then help them add`screen.onclick(move)` and test out the move function.

Finally, ask the student to create a `drawCircle()` function that creates a randomly sized circle with random colors and then call that function within the move function.

Once they have finished, have your student answer the following questions:

- What does the `drawCircle()` function do, and how are the random colors generated?
- How does the function handle mouse clicks, and how is the circle drawn?
- Share your experience and mention any challenges you faced while working on this project.

If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

### GRS9 PROJECT 4: CLICK AND DRAW RECTANGLES

SOLUTION LINK :<https://replit.com/@JuniLearning/Click-and-Draw-Rectangle>

The goal of this project is to practice using the `onclick` function. Your student should program the turtle to draw a rectangle from the center of the screen to anywhere they click on the canvas, in a random color each time.

Encourage the student to work through this project as independently as possible, and help guide them with prompting questions.

If your student is stuck help them recognize that the "x" axis corresponds to the rectangle's length and the "y" corresponds to the rectangle's height.

- If we click the mouse at the coordinates `(50, 30)` what would the width and height of the rectangle be? How can we program the turtle to draw a rectangle using the mouse x and y as the rectangle's width and height?
- To understand how to draw rectangles in all four quadrants, it might help to show your student that when the turtle moves forward a negative amount, it actually moves backward.

**Note**: For this project the goto(0,0) command is very important, or you may have unforeseen bugs.

Once they have finished, have your student answer the following questions:

- How does the `onclick()` command work?
- What happens to the parameters from the `drawRectangle()` function? How are they used?
- What was the hardest part about making this project?

If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS9 SUPPLEMENTAL PROJECT 1: ANY SHAPE STAIRCASE

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS7-Any-Shape-Staircase>

Write a function `drawShape(sideLength, numSides)` which draws a single regular polygon with the number of sides and side length passed in (for example, `drawShape(20, 4)` should draw a square with side length 20). Then, call that function multiple times to draw a staircase made out of a shape with a random number of sides and side length, where the sideLength increases gradually, as pictured.

MEDIUM

### GRS9 SUPPLEMENTAL PROJECT 2: DEBUGGING FUNCTIONS

PROJECT LINK:<https://repl.it/@JuniLearning/GrS7-Debugging-Functions>

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS7-Debugging-Functions-Solution>

Your friend, Kant D. Bugg, just learned how to use functions. He would like to use functions to help him draw a snowman, but he is having trouble using his functions. Help Kant debug his code to draw a snowman! You can copy and paste Kant's buggy code into your student's My Code from the starter project link.

WARMUP

### GRS9 SUPPLEMENTAL PROJECT 3: PYRAMID WITH FUNCTIONS

PROJECT LINK:<https://repl.it/@JuniLearning/GrS7-Pyramid-with-Functions?skipMigration=1>

Draw a pyramid, where the Turtle starts by drawing a tiny triangle at the top of the screen, then draws a slightly larger triangle, and repeats for 50 triangles. However you must write a `drawTriangle(sideLength)` function, which draws a single triangle with the side length that is passed in. Call your `drawTriangle` function many times, with increasingly larger side lengths each time, in order to draw the pyramid.

MEDIUM

### GRS9 SUPPLEMENTAL PROJECT 4: SQUARE INCEPTION WITH FUNCTIONS

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS7-Square-Inception-with-Functions?skipMigration=1>

Remake the Square Inception project, however you must write a `drawSquare(sideLength, r, g, b)` function, which draws a square with the side length and color that is passed in.

WARMUP

### GRS9 SUPPLEMENTAL PROJECT 5: FUNCTIONS PART 2 RECAP

PROJECT LINK:<https://replit.com/@JuniLearning/Functions-2-Recap-Template>

SOLUTION LINK :<https://replit.com/@JuniLearning/Functions-2-Recap>

This is a recap project where students will answer a series of short questions about the topics covered in the module. Have your student copy and paste the questions from the starter link into their file to get started! The goal of this project is for the student to review what they've learned and create a file that they can look back on, that sums up what the module covered (think study guide)!
