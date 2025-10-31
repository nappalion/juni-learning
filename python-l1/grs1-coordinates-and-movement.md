### GrS1 Project 1: Turtle Exploration

Solution Link :<https://replit.com/@JuniLearning/GrS1-Turtle-Exporation-All-Star#main.py>

The goal of this project is for the student to explore the Basic Turtle commands, eventually drawing a square and a triangle. If your student hasn't already, have them read the instructions for the project.

---

**Note**: If your student is already familiar with repeat loops, or asks about them independently, feel free to explain how to write them in Python when the topic comes up. Then allow them to use loops while going through the projects in this first module. No need to stop your student from using them or skip ahead!

---

On the first line, have the student write in `import turtle`. Explain that the student will need this line in every project, because it gives the computer access to the meaning of the instructions we will be using.

Then, **create a turtle**. Have the student pick a name for their turtle, such as juni, then use the line `juni = turtle.Turtle()` to create the turtle. The student can pick any name they desire, as long as it is appropriate.

- If your student runs into an error at any point during this project, skip to the end of the instructor bullets, to the bullet that starts with Error Exploration.

Explain to the student that now that we have a turtle, we can give it commands. Explain that one of the most important things our turtle can do is move forward, and to do this we need a forward command, something of the form `juni.forward(50)`. Have the student **try using a forward command on their turtle**. Emphasize that the name they picked for their turtle must match the name they use in the forward command.

**Introduce the student to the left/right commands**, which will be of the form `juni.left(90)`. Emphasize that the forward command takes an input of pixels, and the left/right commands take inputs of degrees.

Ask the student if they notice the pattern of commands. Guide them to noticing the pattern of `turtles_name.command_name(inputs)`

Challenge the student to **draw a square**, letting them guess and check until they get the solution. Note that this code does *not* need to use a for loop, that will be covered in the next module.

Then introduce the `goto()` command to move them somewhere on the canvas. When they notice the line left behind by the `goto()`, **introduce them to `penup()` and `pendown()`**.

- Some students may be less familiar with coordinates, so use the annotation tools to draw the x and y axes on their screen, and walk them through how the coordinate plane gives an address to each point on the grid.
- For students who are really struggling, it may be beneficial to have them create a whiteboard project in the playground, and do your explanation there, so it will be saved and they can look back on it.

Then, **introduce them to the color command** `juni.color()`, using a string as an input. **Introduce begin_fill and end_fill after creating the following triangle**.

- It is not necessary to explain what a string is, just that they will need quotes around the word.

Challenge them to create a filled-in triangle in a new position with a new color!

**Error Exploration**: When your student gets an error, run through these exercises. If the student gets to the end of a project without an error, ask them what they think will happen if we misspell our turtle's name. Then have them try this out, and use the resulting error as your demo.

- Explain to the student that many times when coding we run into errors, meaning the computer cannot run our code as we wrote it. Emphasize that errors are not a bad thing, but part of the coding process.
- The computer displays errors in the console. Draw your student's attention to the notification that shows in the console tab when there is an error, and ensure they know how to click over and see what the error is.
- Explain that errors are helpful, because the computer tells us why it can't do the code. Help your student identify the line that the error is on, and what kind of error it is. Walk them through how to break down the information the computer is telling us, and use it to fix our code.
- Tell the student what they just did was an example of **debugging**, or fixing code that doesn't do what we want.

Take a moment to show your student **how to write comments in Python** by using a pound or `#` symbol at the beginning of a line.

- Explain to the student that comments are lines that we write in our code when we want to write notes to ourselves that are ignored by the computer.
- They're useful when we want to write out our ideas, add labels to our project, or add a note to revisit a certain part of our project later on.
- Explain that comments are especially important when we work on programming projects in a team, because it's important that every team member has a clear understanding of how the code works.
- Have your student **practice adding a few comments to their project**. They can label certain commands such as how to create a turtle or how to draw a line, any notes they want to add, or even add their name and date to the top of the project!

Now, have your student answer the following questions:

- What is Python?
- What code do you need at the top of every Python with Turtle project?
- What commands did you use to draw a square
- How did you change the code from drawing a square into drawing a triangle?
- What is an error in Python? Why are they helpful?

### GrS1 Supplemental Project 1: Turtle Recap

Project link:<https://replit.com/@JuniLearning/Turtle-Recap-Template>

Solution Link :<https://replit.com/@JuniLearning/Turtle-Recap>

This is a recap project where students will answer a series of short questions about the topics covered in the module. Have your student copy and paste the questions from the starter link into their file to get started! The goal of this project is for the student to review what they've learned and create a file that they can look back on, that sums up what the module covered (think study guide)!

### GrS1 Supplemental Project 2: Open Ended Project- Create a Drawing

For open ended projects, the goal is for students to use what they have learned to make something unique and creative that they want to make. In this open ended project, the student should create a drawing of whatever they want! Some examples are a flower, a landscape, their name, or anything else!

If the student isn't sure what to code, have them look at the other projects in this module for inspiration!
