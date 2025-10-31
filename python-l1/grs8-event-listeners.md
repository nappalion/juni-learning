### GRS8 PROJECT 1: EVENT LISTENER DISCOVERY

SOLUTION LINK :<https://replit.com/@JuniLearning/Event-Listener-Discovery>

The goal of this project is for students to explore event listeners, and try to figure out the concept of an event listener on their own, through things they have been exposed to, namely video games and existing projects in the Juniverse.

Start by asking your student about their experience with videogames. Chat about this for a bit, then go to the [Juniverse](https://junilearning.com/juniverse/) and have them open up a game that looks interesting to them.

- **Note**: Guide them to ensure that they pick a project that is in Python with Turtle and contains event listeners.

Brainstorm with the student **what makes a project a game**. Guide them to the conclusion that a game has to have a player, who can make choices. Point out the ways that they can control the game that they found on the Juniverse. (Most frequently, it will be changing the direction with the arrow keys.)

Discuss with the student how none of their projects thus far have had this element, and brainstorm how we can get something like this in a project. **Guide them to the idea of telling the computer in some way "when I press this button, do this action"**.

Now, tell the student that this is what an **event listener** is! We tell the computer to call a function when a specific action happens.

Have the student create an event listener that draws a square when they press the "s" key. Enforce that when we create an event listener we need three things:

- **A function**: that tells the computer what we want to happen when the event happens (in this case, the function must draw a square)
- A `screen.onkey()` command: Ensure that the student has created the screen, then explain to them that this command connects the event and the function.
- A `screen.listen()` command: Explain to the student that without this command, the computer won't pay attention to the keyboard. This call must go below the `screen.onkey()`calls in our file, and we only need this line one time per project, even if we have multiple event listeners.

**Note**: You may need to **send your turtle to (0,0)** (using `goto(0,0)`) before the event listeners in your project will work.\
**Note**: Our engineering team is currently looking into potential issues with using `screen.onkey()`functions with Replit. You may need to put the  `screen.onkey()` function at the very bottom of your code for event listeners in your project to work.

Once they have finished, have your student answer the following questions:

- What is an event listener?
- Why are event listeners important in games?
- What is your favorite computer game, and what is an example of an event listener from that game?
- What are the three parts of an event listener you used in this project?
- What did the function in this project do? Why was it necessary?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student has completed their Recording Studio Video, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS8 PROJECT 2: ETCH A SKETCH

SOLUTION LINK :<https://replit.com/@JuniLearning/Etch-A-Sketch>

The goal of this project is for students to gain practice writing basic event listeners, building the skills they will use to create games in the future.

For this project, it can be very beneficial to have the student go to the solution link, so they can play through the game first hand. **Just make sure to keep them from viewing the code if possible**!

Ask the student how many event listeners there will be in this project, and what they are. Help them realize there are four.

Have the student get started on the project. Help them with the first event listener, then allow them to work more independently as they move through the other ones.

Once they have finished, have your student answer the following questions:

- How did this project use event listeners?
- If you were going to make this project into a game, what would you add?
- What is another project you could make using event listeners?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student has completed their Recording Studio Video, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS8 PROJECT 3: PICASSO GAME

SOLUTION LINK :<https://replit.com/@JuniLearning/Picasso-Game>

The goal of this project is for students to continue to practice event listener theory and syntax, presenting a less common, but valid, use for them. It also facilitates an interesting conversation about the order that the computer runs the code when event listeners are involved.

For this project, it can be very beneficial to have the student go to the solution link, so they can play through the game first hand. **Just make sure to keep them from viewing the code if possible**!

Help the student determine what the event listeners in this project do. Discuss with the student why the crazy pattern is drawn when they mash the arrow keys.

Have the student work on this project more independently, letting them be the driver while you help them when they are stuck.

**Bonus**: Write two helper functions that move the turtle to a random location and another that chooses a random color in order to simplify the code inside each of the shape drawing functions.

Once they have finished, have your student answer the following questions:

- How did this project use event listeners?
- Why does this project sometimes create crazy patterns?
- What was the hardest part of this project?\
  If your student is working on this for homework you can either have them make a  **Recording Studio Video** where they answer the above questions or have them write down their answers in comments.

Optionally, once your student has completed their Recording Studio Video, have them **share their project**.

- If your student is having trouble sharing their project, watch [this](https://vimeo.com/618182154/1424fee4a9) Loom video with them.

### GRS8 SUPPLEMENTAL PROJECT 1: POLKA DOT GAME

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS8-Polka-Dot-Game>

Program this Polka Dot game, where the up arrow moves the Turtle forward, the down arrow moves the Turtle backward, and the left and right arrows turn the Turtle. Pressing the Space key should draw a circle with random size and color!

MEDIUM

### GRS8 SUPPLEMENTAL PROJECT 2: FRUIT STAND

SOLUTION LINK :<https://repl.it/@JuniLearning/GrS8-Fruit-Stand>

Program the Turtle to draw an orange when the number 1 is pressed, a starfruit when the number 2 is pressed, and and a cherry when the number 3 is pressed.

WARMUP

### GRS8 SUPPLEMENTAL PROJECT 3: OPEN ENDED PROJECT- INTERACTIVE DRAWING

SOLUTION LINK :<https://replit.com/@JuniParties/Event-Listener-Open-Ended#main.py>

For this project, use event listeners to start to make an interactive drawing, where you can only see the end result when you press certain keys in a certain order. In the example, the turtle draws a snowman when you type in "snow", but you can do anything! This is a time to really be creative. **Note**: For this project, the solution link is just an example of how an interactive drawing should work. The student should make their own version of the project, not necessarily a snowman.

For open ended projects, the goal is for students to use what they have learned to make something unique and creative that they want to make. If the student isn't sure what to code, have them look at the other supplemental projects in this module for inspiration!

WARMUP

### GRS8 SUPPLEMENTAL PROJECT 4: EVENT LISTENER RECAP

PROJECT LINK:<https://replit.com/@JuniLearning/Event-Listener-Recap-Template>

SOLUTION LINK :<https://replit.com/@JuniLearning/Event-Listener-Recap>

This is a recap project where students will answer a series of short questions about the topics covered in the module. Have your student copy and paste the questions from the starter link into their file to get started! The goal of this project is for the student to review what they've learned and create a file that they can look back on, that sums up what the module covered (think study guide)!
