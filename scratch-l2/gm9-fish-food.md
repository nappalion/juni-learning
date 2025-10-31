### GM9 PROJECT 1: FISH FOOD

SOLUTION LINK :<https://scratch.mit.edu/projects/468227197>

Have your student play through the demo and identify the different elements of the game that they will have to program in order to create this game. Helpful questions include: what does each sprite do? How do we control it? How does each sprite react to certain events? What variables do we need to keep track of? How does the game end?

Have the student create a blank Scratch project, and create a comment in the project to write out the different steps of what we will need to code. Note that they are creating this project from a blank project in preparation for their Master Project! They should set up their own sprites and backdrops to create Fish Food.

**Instructor Note**: One of the trickiest parts of this project is that we have to both use the purple `size` block to get and change the physical appearance of the player fish, and we have to use a size variable to keep track of this size across sprites. Alternatively, instead of taking this approach, you can also access the properties of other sprites using the light blue "(size) of (sprite)" block in the Sensing section. This way, you can directly access the size property of another sprite instead of using a global variable

**Instructor Note**: Here are the final levels the fish can reach in the solution demo:

- size 20-40: Guppy
- size 40-80: Goldfish
- size 80-120: Flounder
- size 120-160: Barracuda
- size 160-200: Bluefin Tuna
- size 200+: Blue Whale

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GM9 SUPPLEMENTAL PROJECT 1: PLATFORMER PAL

PROJECT LINK:<https://scratch.mit.edu/projects/343651574/>

SOLUTION LINK :<https://scratch.mit.edu/projects/343348430/>

Help our pal collect the magic keys and to get through the levels of this platformer!

1\. Take a look at the backdrops for each level and notice how they will all involve different code. Let's make message broadcasts for each level so that we can organize our code a little bit better.

2\. When the green flag is clicked, switch the backdrop to Level 1 and broadcast Level 1.

3\. When Pal receives Level 1, we should tell it where to go on the stage. Now, we need a forever loop that tells Pal to stay on the ground and move with the arrow keys. It might help to separate this code into functions.

4\. To make Pal stay on the ground, we want it to move down if it's not touching green. (Hint: try using a "repeat until" block.)

5\. Pal should move left and right using the left and right arrow keys.

6\. If the user presses the up arrow key, make Pal jump. To make Pal jump, increase its y position and let it move left and right. (Challenge: Try to make it so Pal can't jump through platforms.)

7\. Choose where you want the magical key to be placed for Level 1, and tell it to go there when it receives the message broadcast.

8\. When Pal gets to the key, switch to the next backdrop, broadcast the next level, and stop the Level 1 script.

9\. Repeat all of the same steps for Level 2, but this time make sure that when Pal touches the brown pitfall, it falls down and broadcasts to restart the level.

10\. Repeat all of the same steps for Level 3, but this time make sure to tell the teleporters where to go, and make Pal go to teleporter out when it touches teleporter in.

11\. When the user collects the key on Level 3, broadcast the end of the game and switch the backdrop.

12\. Add any sounds or other special effects you want to the game!

**Instructor Note**: Based on this game, the student may want to create another platformer game on their own as a side project (and/or for their Master Project). They can also add extensions to this game, such as adding coins to collect, adding lives, and creating new levels.
