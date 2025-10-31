### Scratch basics

**Instructor Note**: If the student has 3+ months of Scratch experience, please have the student open up [scratch.mit.edu](https://scratch.mit.edu/), make sure they are signed in, and **skip this section and proceed to Project 1**.

Navigate to [scratch.mit.edu](https://scratch.mit.edu/). Make sure the student is signed into their Scratch account. If they have not created their Scratch account yet, click Join Scratch in the top right of the screen and help them set up their account.

Click Create at the top of the screen. This will create a new Scratch project for us. Let's go through the basics of Scratch!

Start with the different **code blocks**. These are like building blocks we will use to build our program! Move through a few different sections and look at different blocks. Choose the `move` block from Motion and drag it into the script.

The **script** is lots of different code blocks put together. Like the script of a play, they will go in order from top to bottom, and the computer will read the blocks to figure out what to do. Try clicking on the `move 10 steps` block and see what happens.

We see that the cat is moving, following the directions of our script! The cat is a **sprite**, one of the different objects or characters in Scratch that will respond to your code.

The **green flag** is what we click every time we want the script to run. From the Events section, drag the `when green flag clicked` block directly above the `move 10 steps` block in our script. Have the student read the whole script out loud. What do you think will happen when we click the green flag now? Try it out!

View 1 Recording

### GS1 Project 1: Hungry Hippo

Solution Link :<https://scratch.mit.edu/projects/304003593/>

Today, we're going to play a game you'll be able to create **by the end of this course!** Show your student the game and have them read the instructions. After they have tried it one or two times, ask them to summarize how each sprite behaves in the game. How do we control the hippo? What happens when the cheesy puffs touch the hippo? How do the score and timer work?

We're going to create a custom version of this game with whichever characters the student would like. Create a new project, and have the student choose a sprite to be the eater.

Based on what the student can implement in their version of the game, **you will decide where they should start in the course**.

Start by creating the controls for the eater, using the left/right/up/down arrow keys. Have the student find the block in Events that is related to a key being pressed, and pick one arrow key to start with. Explain that we need to use the `point in direction` block in Motion to make sure our eater is pointing in the correct direction before they can `move 10 steps` in that direction. Have the student complete the code for the remaining three directions, and celebrate how our eater can now move around!

Once the controls for the eater sprite are completed, you may be able to place the student in the course. **If the student did not know how to implement the controls of the game, meaning event listeners were new to them, they should start in GS 2**. Congratulate the student and move on to GS 2. **You do not need to finish the rest of this game with your student** in this case.

**Otherwise, if the student easily accomplished implementing the controls,** they will be able to start after the modules covering event listeners. To see where they should start, you can move onto implementing the other aspects of the game. From this point on, you can stop working on the game whenever the student runs into something they don't know how to do! **Then, you can move on to the module that teaches what they have trouble with in the course** and then the student will move through the course from there.

Start by working on the object that the player collects. Have the student choose a sprite for this object. Guide the student to understand that when the game starts, this sprite should check if it's touching the eater, and if it is, go to a random position. It has to continuously check for this state forever! The student should drag the code blocks into place for this object, noting that it has a different script than our eater. Invite your student to add sounds and other effects where possible. Once they are happy with how the eater interacts with this object, show them how to right click on the object and duplicate it so that there are two or three objects to be eaten.

Our game would be a lot more interesting if we could keep track of how many points we have, based on how many objects we have eaten! Explain to the student what a variable is and how we create a variable in Scratch. Every time our eater successfully eats an object, we should change our score by 1. We also have to set our score to 0 when the game starts.

Now that we have a score, it would be nice to have a limit on how long the game goes on, otherwise it will go on forever. Let's program a timer. Guide the student to understand that we have to create a variable for the timer that starts at 60, and then changes by -1 and waits for 1 second, repeating this 60 times, until we use the `stop all` block to stop the game. The student should drag the code blocks into place for the timer.

If time permits, the student can include a background that changes when the game ends, and extra objects that are worth bonus points or negative points. Advanced students can add a button that adds in another sprite into the game that bounces around and needs to be avoided.
