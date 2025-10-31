### EVENT LISTENERS

What do you think an **event listener** is? An event listener is a way to make our sprite wait and *listen* until a certain *event* happens, and then it will react to that event in the way we tell it to.

Can you remember any of the event listeners that you used to make the Hungry Hippo game? Click on the Events section. There were the `when green flag clicked` and `when arrow key pressed` blocks. Talk about how these blocks made the sprite do something in response to a certain event, whether it is the green flag being clicked or a certain key being pressed.

### GM1 PROJECT 1: DRAGONFLY EVENTS

PROJECT LINK:<https://scratch.mit.edu/projects/287707460/>

SOLUTION LINK :<https://scratch.mit.edu/projects/284408078/>

1\. When the green flag is clicked, make the dragonfly go to a random spot on the stage.

2\. When the arrow keys are pressed, make the dragonfly move 20 steps in that direction.

3\. When the dragonfly is clicked, make it change its color.

4\. When the space bar is pressed, make the dragonfly make a popping sound.

5\. When 1 is pressed, make the dragonfly "pop" and then go to a random position.

6\. When 2 is pressed, make the dragonfly say something ("Buzzzz", for example).

7\. When 3 is pressed, make the background change.

Challenge: can you add another sprite that is moves around using the WASD keys?

### LOOPS

When have you heard the word "loop" before? What do you think loops are for in programming? **Loops** let us repeat code however many times we want!

Discuss with the student why loops might be helpful. For example, we don't have to copy our code a bunch of times, we can keep our code simpler, and some things would be impossible without loops (i.e. things that happen forever).

Open a new Scratch project. Have your student click on the Control section and look at the `repeat` and `forever` blocks. Discuss what these might be used for. Point out that both of these blocks have a "mouth" where we can insert other code blocks to be repeated!

Show your student an example of repeating the `move __ steps` and `turn ___ degrees` blocks. Start with the `repeat` block and then try the `forever` block.

### GM1 PROJECT 2: DRAWING MOUSE

PROJECT LINK:<https://scratch.mit.edu/projects/289744824/>

SOLUTION LINK :<https://scratch.mit.edu/projects/289445069/>

1\. Add an event listener so that when the flag is clicked, everything gets erased.

2\. Add an event listener so that when the 1 key is pressed, the mouse draws a square (using a loop) in a random location.

3\. Add a similar set of blocks so that the mouse draws a triangle. **Instructor Note**: If you haven't already, this would be an appropriate time to show your student the "Duplicate" option from the right-click menu.

4\. Add a similar set of blocks so that the mouse draws a circle. **Instructor Note**: Explain that when a computer draws a circle, it simply draws a shape with many little short sides, and all of the turns add up to 360 degrees.

5\. What other shapes can you create? Make some other sets of blocks that draw other shapes (e.g. an octagon, a star, etc.).

**Instructor note**: Advanced students may want to add other "random" features, such as random color, direction, etc. Random numbers will be introduced in their own unit later on, but may be introduced here if the student shows interest and understanding.

### CONDITIONALS

In programming, a lot of the time we only want something to happen *if* something else is true or has been done. A **conditional statement** is something that needs be met in order for something else to happen.

Discuss with your student about "conditionals" in real life, emphasizing the *if/then* aspect of such situations. Some examples include: If you eat your dinner, then you can have dessert. If you get your homework done, then you can play videogames. If it is cold outside, then you need to wear a jacket.

In addition, usually when we are checking a condition, there is more than one thing that can happen as a response to that condition. This is when a **if... then... else** conditional statement might come into use!

Open a new Scratch project. Take the time to introduce the student to the various conditional blocks, in addition to asking for user input. Here are some rough projects you can use as guidance: [if/then](https://scratch.mit.edu/projects/291556170/editor/), [if/then/else](https://scratch.mit.edu/projects/293366003/editor/), [user input](https://scratch.mit.edu/projects/294405966/editor/).

### GM1 PROJECT 3: MATH FACTS

PROJECT LINK:<https://scratch.mit.edu/projects/295332936/>

SOLUTION LINK :<https://scratch.mit.edu/projects/294539961/>

1\. When 1 is pressed, have Gobo ask a question like "What's 9-7?" Based on how the user answers, Gobo should change his costume, make a sound, and/or say something to indicate a correct or incorrect answer.

2\. When is 2 is pressed, have Gobo ask a question like "What's a number less than 0?" Based on how the user answers, Gobo should change his costume, make a sound, and/or say something to indicate a correct or incorrect answer.

3\. When 3 is pressed, have Gobo ask a harder math question that allows the user to keep answering until the answer is correct. Gobo should indicate each time whether the answer was correct or incorrect. **Instructor Note**: Be sure to emphasize the fact that the sprite needs to "ask" forever until the user answers correctly, so the forever block needs to go around everything. Also, once your student puts in the condition to check if the number is too low or too high, point out that we had to put a condition inside of another condition. This is called a "nested conditional," and it's an important way that we can check to see if more than one thing is true at the same time.

### VARIABLES

Variables are places that we store information that can change. Variables can store words, numbers, etc. Variables are helpful when we want to keep track of something like a score or time.

Open a new Scratch project. Have your student click on the Variables section and show them how to make a variable and use the `set __ to __` and `change __ by __`blocks.

Using a repeat block, make the cat say the numbers 1 to 10 (one by one). Here is a [reference project](https://scratch.mit.edu/projects/299090042/editor/).

Ask your student to figure out how to make the cat count backward from 10 to 0, and then how to count backward from 100 to 0 by 10s.

### GM1 PROJECT 4: SPEED CLICK

PROJECT LINK:<https://scratch.mit.edu/projects/299327014/>

SOLUTION LINK :<https://scratch.mit.edu/projects/299311602/>

Let's make a game: you get 10 seconds to click on the button as many times as you can. When the time is up, you can't click on the button anymore!

1\. Make a variable to keep track of the number of clicks.

2\. Use an event listener so that when the sprite is clicked, the variable goes up by one. Make the button switch to the pressed costume and make a sound, too!

3\. Make a variable that keeps track of time.

4\. When the green flag is clicked, make the timer start from 10 and count down to 0.

5\. Before the timer starts, make the button say "Ready...", "Set...", and "Go!" for one second each.

6\. When time runs out, make the button hide. Remember, if we make it hide when the game is over, that means that we need to show it when the game starts.

**Instructor Note**: For advanced students, make another variable called "Timer going?" and set it equal to "True" right before the timer loop, and then set it to "False" right after. Use that variable so that you can only click on the button when the timer is going (this way you don't have to hide/show the button, and you won't be able to click on the button before the timer starts).

### MESSAGE BROADCASTING

Previously, we learned about how to use conditional statements to do something if something else happens. However, we haven't learned how to make this work across different sprites. For example, we might want a sprite to say something once another sprite is done moving. In these situations, we use **message broadcasting**.

Open a new Scratch project. Have your student click on the Events section and and look at the `broadcast __` and `when I receive __` blocks. Explain that broadcasting is a way that sprites can send each other messages to trigger/start certain parts of our code.

Using [this project](https://scratch.mit.edu/projects/300994620/) as a rough guide, show the student how to make the ball start bouncing only after the cat is done talking.

### GM1 PROJECT 5: DANCE OFF

PROJECT LINK:<https://scratch.mit.edu/projects/301002220/>

SOLUTION LINK :<https://scratch.mit.edu/projects/300644693/>

It's dancing time! Let's give each sprite a turn to "perform" on the stage.

1\. When the green flag is clicked, make the ballerina glide to the middle of the stage and cycle twice through all of her costumes. When she's done, have her glide off to the right side of the stage.

2\. One by one, make each of the other dancers do the same thing. Can you add some clapping between each performer? We also need to be sure to make them start back on the left when the green flag is clicked!

3\. A dance party isn't very fun without music! Add some code to the backdrop so that it plays some dancing music forever. When Champ is done dancing, broadcast a message that stops the music.

4\. Can you make it so that the lights change, too? How about some clapping once everyone is done?

**Instructor Note**: For extra practice, the student can use their creativity to build their own custom Dance Off project. where each sprite will do something and then communicate to the next sprite to go. Apart from cycling through costumes, the student could also make sprites spin, draw a picture, move around on the screen, etc.

### GM1 PROJECT 6: HEDGEHOG RACE

PROJECT LINK:<https://scratch.mit.edu/projects/304551665/>

SOLUTION LINK :<https://scratch.mit.edu/projects/305082197/>

Have your student play through the demo and identify the different elements of the game that they will have to program in order to create this game. Helpful questions include: what does each sprite do? How do we control it? How does each sprite react to certain events? What variables do we need to keep track of? How does the game end?

Create a comment in the project to write out the different steps of what we will need to code.

Starter code is provided, but the student is also welcome to create a project from scratch with custom sprites, costumes, and backdrops.

**Instructor Note**: The solution provided uses the `wait until ___` block. Other solutions not using that block may exist, but it shouldn't be too difficult for the student to pick out this block and incorporate it appropriately.

**Instructor Note**: Ideas for extensions for this game include: adding another button that stops the whole game, adding a timer that shows how long it takes to reach the end, and making the hedgehogs customizable by clicking on them to change their color.

### GM1 PROJECT 7: ASTEROID DODGE

PROJECT LINK:<https://scratch.mit.edu/projects/303001451/>

SOLUTION LINK :<https://scratch.mit.edu/projects/302948550/>

Have your student play through the demo and identify the different elements of the game that they will have to program in order to create this game. Helpful questions include: what does each sprite do? How do we control it? How does each sprite react to certain events? What variables do we need to keep track of? How does the game end?

Create a comment in the project to write out the different steps of what we will need to code.

Starter code is provided, but the student is also welcome to create a project from scratch with custom sprites, costumes, and backdrops.
