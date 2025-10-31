### GRS10 PROJECT 1: RAINBOW SQUARE INCEPTION

SOLUTION LINK :<https://replit.com/@JuniLearning/Rainbow-Square-Inception>

The goal of this project is to have the student work through more complicated nested loops, and to learn how to apply the concept of gradual change to changing colors.

Ask the student to look at the gif and describe the difference between this project and the projects they worked on in Nested Loops Part 1. Have them pull up their solution for **GrS6 Project 2: Square Inception**.

Have them move through this project more independently. Have them start by **coming up with a plan for what changes they will make to the project from last time, and in what order**.

- The changes they should have to make are adding more squares to each set, turning fewer degrees at the end of the loop, and making the rainbow pattern.
- Then, help them work through the changes they want to make, in the order they described

It is possible they will have never made the colors gradually change. If this is true for your student, it may be helpful to **review GrS5 a bit**. You can also:

- Show them an RGB color picker to reinforce their knowledge of how RGB colors work
- Make sure that the student knows that to create the random rainbow pattern, we set one color to 0 and set the other two randomly. Then, we only increase the color set to zero.
- Have them experiment with what happens when we increase all the colors, rather than just one, or when we start all the colors at 0

Optionally, once your student has completed their project, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS10 PROJECT 2: SNOWFLAKE

SOLUTION LINK :<https://replit.com/@JuniLearning/Snowflake>

The goal of this project is to have the student work through some more common problems that come up while working with nested loops, to be able to use multiple nested loops, and to gain practice placing code in the correct loop.

Show the student the final solution. What steps is the computer taking to draw each snowflake? Slow down the drawing speed if necessary.

For each branch, **the computer is going forward a little bit, drawing the two side branches, and repeating, until it finishes all of the little branches. Then, it goes to make another branch**.

Have the student try to code the snowflake, using the knowledge that they gained by watching how the snowflake was drawn. Allow them to **guess and check** a lot through this process, and make small changes until they get the shape they want.

How would we make a smaller snowflake? Longer/shorter side branches? More/fewer main branches? Let the student make adjustments until they like how the snowflake looks.

- The student can also make the snowflake white and practice changing the background color to blue. You can also show the student how to make the pen width wider with `t.pensize()`.

Once they have finished, have your student answer the following questions:

- What does each loop do in this project?
- How can you change the lengths of each branch? Make them longer or shorter.
- Can you make the snowflake be drawn in a random place each time? What would you have to do?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student has completed their Recording Studio Video, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS10 PROJECT 3: WINTER WONDERLAND

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS10-Winter-Wonderland>

The goal of this project is to have the student work through some more common problems that come up while working with nested loops and functions together, to be able to use multiple nested loops, and to gain practice placing code in the correct loop.

Start off by having the student copy their code from their Snowflake project into the code editor.

Explain that we are going to convert their previous code into a function that we can use over and over again to draw all sorts of different types of snowflakes.

Tell your student the best way to accomplish this is to make a function which replicates their Snowflake project when called with the proper arguments, and then leveraging that function to complete the assignment.

Ask your student what three parts of their code represent the arguments we want to make: `numBranches`, `branchLength`, `sideBranchLength`.

The latter two parameters should be easy for your student to identify, but `numBranches` might be a bit more difficult for them to identify. Let them attempt to implement this variable before pointing out that we can control what angle our branches need to be drawn at using `360 / numBranches`.

After they complete the function, have them test it out by drawing their original snowflake.

Next, have them feed in random arguments into the function using a loop. They should be able to figure this process out on their own, so try and advise them as little as possible.

Optionally, once your student has completed their project, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS10 SUPPLEMENTAL PROJECT 1: SPIRAL STAIRCASE

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS6-Spiral-Staircase>

Draw this spiral staircase pattern, as you see below!

WARMUP

### GRS10 SUPPLEMENTAL PROJECT 2: DIZZY HEXAGON

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS6-Dizzy-Hexagon>

Draw this dizzy hexagon pattern, with 100 randomly colored hexagons in a spiral pattern!

CHALLENGING

### GRS10 SUPPLEMENTAL PROJECT 3: DOT GRID

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS6-Dot-Grid>

Generate this matrix of dots, which has a variable number of rows and columns depending on what's stored in your `numRows` and `numCols` variables. You should also use a `distance` variable to define the distance between each dot. Note that you can use `t.dot()` to have your Turtle stamp a dot wherever it is located!

**Instructor Note**: As a challenge extension, the student can try a to make a few different Dot Grids with these characteristics: (1) make every column a random color, (2) make every row a random color, (3) make every dot a random color.
