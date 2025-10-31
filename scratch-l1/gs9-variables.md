### Variables

We've been learning how to use the "ask" block to get the user to type something in. What if we wanted to save what they typed in so we could use it for later?

Variables are places that we store information that can change. Variables can store words, numbers, etc. Variables are helpful when we want to keep track of something like a score or time.

Open a new Scratch project. Have your student click on the Variables section and show them how to make a variable and use the `set __ to __` and `change __ by __` blocks.

Using a repeat block, make the cat say the numbers 1 to 10 (one by one). Here is a [reference project](https://scratch.mit.edu/projects/299090042/editor/).

Ask your student to figure out how to make the cat count backward from 10 to 0, and then how to count backward from 100 to 0 by 10s.

### Adding variables to our projects

In the projects we've done so far, can you think of any projects that would benefit from adding variables to our code? Guide your student towards thinking about these projects and how it could be helpful to keep track of information in those projects. These are good ways to introduce variables in a natural way.

For example, in the Hungry Dinosaur project, we can add a score variable to keep track of how many bananas have been eaten. (When should the variable be increased? When should it be reset?)

What about Egg Protect? Bug Eater?

### GS9 Project 1: Speed Click

Project link:<https://scratch.mit.edu/projects/299327014/>

Solution Link :<https://scratch.mit.edu/projects/299311602/>

Let's make a game: you get 10 seconds to click on the button as many times as you can. When the time is up, you can't click on the button anymore!

1\. Make a variable to keep track of the number of clicks.

2\. Use an event listener so that when the sprite is clicked, the variable goes up by one. Make the button switch to the pressed costume and make a sound, too!

3\. Make a variable that keeps track of time.

4\. When the green flag is clicked, make the timer start from 10 and count down to 0.

5\. Before the timer starts, make the button say "Ready...", "Set...", and "Go!" for one second each.

6\. When time runs out, make the button hide. Remember, if we make it hide when the game is over, that means that we need to show it when the game starts.

**Instructor Note**: For advanced students, make another variable called "Timer going?" and set it equal to "True" right before the timer loop, and then set it to "False" right after. Use that variable so that you can only click on the button when the timer is going (this way you don't have to hide/show the button, and you won't be able to click on the button before the timer starts).

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS9 Project 2: Spider Smash

Project link:<https://scratch.mit.edu/projects/299272518/>

Solution Link :<https://scratch.mit.edu/projects/299094220/>

Let's make a whack-a-mole style game, where you have one minute to get as many points as possible.

1\. Let's start with the code for the hammer. When the green flag is clicked, make the hammer go to the mouse-pointer forever.

2\. If the mouse is down, then make the hammer switch to the smash costume and play the whoosh sound.

3\. Program the code for the spider. When the green flag is clicked, make the spider go to a random position and then wait two seconds (doing this forever).

4\. There are two conditions that need to be true for the spider to be smashed (and for us to get a point!). Check forever if the mouse is down and if the spider is touching the hammer.

5\. When these things are true, then add a point to the score, make the spider go to a random location, and play the "crunch" sound.

6\. Add a timer so that you only have a certain amount of time to get as many points as possible.

**Instructor Note**: For advanced students, when the time runs out, play a different sound based on what the score was (e.g. cheer if score > 50, clap if score > 20, otherwise "oops").

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS9 Supplemental Project 1: Counting Steps

Project link:<https://scratch.mit.edu/projects/327635693/>

Solution Link :<https://scratch.mit.edu/projects/327634746/>

How many steps does a zebra take in a day? Let's use a variable to count them!

1\. Start by creating a variable to keep track of how many steps our zebra will take. Set the variable to zero when the green flag is pressed.

2\. Using event listeners, make the zebra move left and right when those arrow keys are pressed.

3\. Switch to the next costume whenever the zebra moves so it looks like it's taking steps!

4\. Increase the number of steps by one each time the zebra takes a step.

Medium

### GS9 Supplemental Project 2: Hungry Crab

Project link:<https://scratch.mit.edu/projects/327610777/>

Solution Link :<https://scratch.mit.edu/projects/327610727/>

This crab is starving! Use the arrow keys to help him eat the cheesy puffs.

1\. Start by making the crab move left and right using the arrow keys.

2\. Now, let's work on the cheesy puffs. Move the sprite to a random location at the top of the screen when the green flag is pressed. (Hint: You'll need to combine the "go to" block with the "pick random" block, using your knowledge of X and Y coordinates.)

3\. Make the cheesy puffs fall down on the screen forever. The faster they fall, the harder the game is!

4\. When the cheesy puffs are close to the bottom of the screen, make them go back to a random position at the top of the screen.

5\. Create a variable to keep track of how many cheesy puffs the crab has eaten. Make sure to set it to zero when the green flag is pressed, and increase the score by one when the crab touches the cheesy puffs.

6\. Add costume changes and sound effects so that it looks like the crab is eating!

**Instructor Note**: For extra practice, students can remake a version of this game with their own custom sprites and backdrops without referencing their original code.

Challenging

### GS9 Supplemental Project 3: Lunch Money

Project link:<https://scratch.mit.edu/projects/327607937/>

Solution Link :<https://scratch.mit.edu/projects/327607840/>

It's time for lunch! Let's see what we can buy with the lunch money we have.

1\. Start by asking the user how much lunch money they have and then store it in a new variable.

2\. Next, keep asking the user what the want to buy until they say done, and then stop the program.

3\. Using conditionals, see what item they asked for and then check if they have enough money for that item. If they don't, say that they don't have enough, otherwise, take the appropriate amount of money from the lunch money variable.

4\. When they have zero dollars left, tell them they are out of money and then stop the program.

5\. After they buy an item, tell them how much money they have left.
