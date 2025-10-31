### GRS5 PROJECT 1: FIREWORKS

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS5-Fireworks>

The goal of this project is to get students to put together that they can use loops and variables in conjunction to solve problems. Have them use a variable like lineLength to draw a randomly colored line and then turn slightly and move the turtle to (0,0). Then, have them loop 100 times and increment this variable to create the pattern.

Show the student the final solution. What steps is the computer taking to draw the firework? Slow down the drawing speed if necessary.

Once the student understands that the turtle is starting from the center, drawing a line, turning a small number of degrees, and going back to the center, have them start coding.

Ask the student if they have any idea how we can make the line grow each time we draw it. Let them guess, then explain that we need to create a variable outside of the loop and increment it at the end of the loop.

- Incrementing means we update the value of the variable by adding a number to it. Show the student how to do this in the code (i.e. `lineLength = lineLength + 1`, or in shorthand, `lineLength += 1`).

Tell your student this is a type of **reassignment** because we are giving our variable a new value than the one it was originally assigned.

Discuss with your student that the equals sign in coding is **not** the same as the one we use in math. It is the assignment operator, which means that `x = x + 1` is not trying to show that both sides are the same, but that x is now going to be one larger.

The `+=` operator will increment the value of a variable by the amount on the right hand side, and there are similar operators such as `-=`, `*=`, `/=`.

Have the student experiment with changing the turn degrees, the number of repeats, and the amount lineLength increases by. How will changing each of these numbers change the appearance of the firework?

Once they have finished, have your student answer the following questions:

- How is the equal sign different in coding from in math?
- Why is it useful to use variables and loops together?
- How much longer is lineLength after the last loop than it was at the start?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS5 PROJECT 2: WHILE LOOPS EXPLORATION

SOLUTION LINK :<https://replit.com/@JuniLearning/While-Loops-Exploration>

Start by telling the student that there is another type of loop called a **while loop**.

Explain that we use while loops most commonly when we are unsure of how many loops we will need to complete a task. This is different than with a for loop where we commonly know how many times we will want that loop to run.

Tell them that while loops can check a condition, just like an if statement, to determine whether or not it should continue repeating.

Show your student a simple example of a while loop that continues forever, for example `while 1 == 1: t.forward()`

Now, let's try changing our loop so that our condition is false. What do you think will happen?

- Show the student that the loop doesn't repeat when we set the condition to false. You can use an example for this such as `while 1 == 2: t.forward()`

So far we've seen that while loops can repeat forever or not at all. Let's try a condition which will make our loop repeat until the condition is no longer true and then stop. We're going to do this by programing our turtle to move forward until it gets to the stop sign. The turtle should move forward **as long as** it's x coordinate is negative. \*\*\*\*

Now we are ready to start on our solution to this project! Start by having your student draw their stop sign by programming a turtle to draw a red ocatagon.

- Tell the student that in order to write with the turtle, we can use `t.write("words")` where `"words"` are the words you want the turtle to write.
- They can also customize the writing by using a longer command such as `t.write("words", align="center", font=("Arial", 16, "normal"))` and changing the information after `font=`. The writing will be the same color as the turtle, so if they want to change the color of the writing, first change the color of the turtle.
- Have your student program the turtle to go to the middle of their stop sign and write "STOP."

Next, guide your student to writing a while loop that moves the turtle forward and **repeats as long as the turtle's x coordinate is less than 0**.

- Make sure they program the turtle to start on the left side of the screen so that they can see it stop when it reaches the center.
- Let's also have the turtle print out it's x coordinate as it moves to see exactly where it stops and starts.

- Guide the student to add in the line `t.write(t.xcor(), font=("Arial", 16, "normal"))` to print the turtle's x coordinate.
- Have the student run the code and ask what they think. They might say it looks messy since the turtle is writing over it's old text.
- Let's clear the screen in between each time the turtle writes by adding `t.clear()`before the turtle writes again.

- Now the student should see the turtle moving across the screen and stopping at the stop sign.
- What's the last x coordinate that the turtle prints before it stops?

- Help your student understand why the last coordinate printed is -1: because the while loop repeats as long as the x coordinate is **less than** zero and stops repeating when the coordinate is equal to zero.
- Show your student what happens if we change the loop condition to repeat `while t.xcor() <= 0`

Try changing your while loop so that the turtle moves forward as long as the x coordinate is greater than or equal to 0. Does the turtle ever stop?

- Explain that if the while loop condition is always true, the program will run indefinitely.

### GRS5 PROJECT 3: SQUARE SPIRAL

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS5-Square-Spiral>

Explain to your student that we can also use a counter variable to control our while loop. This allows us to build a while loop that will repeat a certain number of times. Code a simple while loop for your student using a `counter` which terminates after 5 or so iterations.

They are now ready to start this project. Ask them how this project is similar to the Fireworks project. It might also help to have them look at their previous code.

The student will create variables for the `lineLength` and a `counter` for the while loop, and then increment both after turning 90 degrees each iteration to draw the pattern.

Have the student use a while loop to increment `lineLength` and `counter` during each iteration.

Also during each iteration, have them change the color of the line, have the turtle move forward by `lineLength`, and turn by 90 degrees.

Once they have finished, have your student answer the following questions:

- How does a while loop work?
- When would you want to use a while loop instead of a for loop?
- How do we use `counter` with a while loop?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student is done, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS5 SUPPLEMENTAL PROJECT 1: RAINBOW NINJA STAR

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS5-Rainbow-Ninja-Star>

Draw a ninja star pattern! Just like Fireworks, the turtle should always start in the center at (0,0), but the motion it follows outward should look like the example. Each "blade" of the ninja star should change color gradually, creating a rainbow effect. (Hint: How can we change one of the values of r, g, or b gradually in our code?)

MEDIUM

### GRS5 SUPPLEMENTAL PROJECT 2: INTO THE VOID

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS5-Into-the-Void>

Draw this pattern! Start with the square in the middle, and each subsequent square should be turned slightly and grow a little larger.

CHALLENGING

### GRS5 SUPPLEMENTAL PROJECT 3: OUT OF THE VOID

SOLUTION LINK :<https://replit.com/@JuniLearning/GrS5-Out-of-the-Void>

Draw this pattern! Start with the triangle spiral pattern, and note that when we call `t.forward()`with a negative number, the turtle will simply move forward in the opposite direction.

CHALLENGING

### GRS5 SUPPLEMENTAL PROJECT 4: TURTLE RACE

PROJECT LINK:<https://replit.com/@JuniLearning/Turtle-Race-Starter>

SOLUTION LINK :<https://replit.com/@JuniLearning/Turtle-Race-Updated#main.py>

In Turtle Race, three turtles line up together at the starting line. The race track is marked with vertical lines every 20 pixels. The turtles race by each moving forward a random small number of steps until one or more turtles make it past the finish line at x = 100. At the end of the race, the turtle that has traveled the farthest says "I win!"or the tied turtles say "Tie!"

**Instructor Note:** For most students, you'll want to share the following **[starter code](https://replit.com/@JuniLearning/Turtle-Race-Starter)** with your student to help them draw the lanes. Share **[this link](https://replit.com/@JuniLearning/Turtle-Race-Starter)** with your student and have them copy it into their code to get started.\
For advanced students, you can challenge them to draw the lanes without the provided starter code.

MEDIUM

### GRS5 SUPPLEMENTAL PROJECT 5: REASSIGNMENT AND WHILE LOOPS RECAP

PROJECT LINK:<https://replit.com/@JuniLearning/Reassignment-and-While-Loops-Recap-Template>

SOLUTION LINK :<https://replit.com/@JuniLearning/Reassignment-and-While-Loops-Recap>

This is a recap project where students will answer a series of short questions about the topics covered in the module. Have your student copy and paste the questions from the starter link into their file to get started! The goal of this project is for the student to review what they've learned and create a file that they can look back on, that sums up what the module covered (think study guide)!
