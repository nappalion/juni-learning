### INTRODUCTION TO CONWAY'S GAME OF LIFE

Have you heard of Conway's Game of Life? Conway's Game of Life is a **cellular automation** game developed in the 1970s by a mathematician named John Conway. A cellular automation game is a game that has a grid of cells either alive or dead, and follows a certain set of rules. You can think of it as a simulation for cell growth or decay. Conway's Game of Life is a relatively simple cellular automation game, with only 4 rules.

It is a **zero-player game**, meaning that the simulation progresses entirely on the original input and rules and not from player input.

The rules of Conway's Game of Life are simple yet can create incredibly intricate designs. They are also based on real life rules like overpopulation, underpopulation, and reproduction.

You can take the student to <http://pi.math.cornell.edu/~lipa/mec/lesson6.html> for more information on the game. You can also take the student to <https://bitstorm.org/gameoflife>to interact with a simulation and learn the rules.

Here are the rules of Conway's Game of Life:

- Any live cell with fewer than two live neighbours dies, as if by underpopulation.
- Any live cell with two or three live neighbours lives on to the next generation.
- Any live cell with more than three live neighbours dies, as if by overpopulation.
- Any dead cell with exactly three live neighbours becomes a live cell, as if by reproduction.

### AM13 PROJECT 1: CONWAY'S GAME OF LIFE

SOLUTION LINK :<https://repl.it/@JuniLearning/AM13-Conways-Game-of-Life?skipMigration=1>

Brainstorm with the student what steps are needed to implement Conway's Game of Life.

Have the student start by creating the grid and printing it out.

Create a simple still life input file (like `square.in`) and have the student read in the file. If the program is correct, the animation should be a still life.

Have the student figure out how to update the grid with each generation of life, and how to implement the four rules into a function.

Each generation should be separated by a short pause to make it seem like a stop-motion animation

When the student has completed the project, go to <http://pi.math.cornell.edu/~lipa/mec/lesson6.html> first for simple ideas of starting coordinates, and then <http://www.radicaleye.com/lifepage/glossary.html> for ideas of complicated starting coordinates.

### AM13 PROJECT 2: TWO-PLAYER CONWAY'S GAME OF LIFE

SOLUTION LINK :<https://repl.it/@JuniLearning/AM13-Two-Player-Conways?skipMigration=1>

Have your student read about the extended version here: <http://pi.math.cornell.edu/~lipa/mec/lesson6.html> (the description is in an orange box towards the bottom of the page).

Have the student copy their program over to the new project. Modify the board so that it is much smaller (or the game takes forever).

This program will take two inputs for the starting blocks of each player. Have the student read in both starting blocks (they are still life squares but potentially can be any kind of starting block.

The grid will no longer be boolean. Instead, it will need to hold 0 (for dead), 1 (for player 1) and 2 (for player 2). The printed grid also should show the row and column numbers so that the user can identify which row and column to select.

The function to check neighbors will need to check for both 1s and 2s now.

The program needs to count the number of 1s and 0s for each updated generation and end when there are no longer any cells alive for one player.

Each turn, the program must ask for one coordinate to add a cell and one coordinate to delete the cell. Both actions happen before the next generation of cells.

Have the student work independently on this project and see if they can figure out what must be changed.

Mention to the student that a strategy for this game may be to strategically delete one's own cells.

**Extension**: allow the program to play out 10 life cycles at once so we can see battles more clearly.

### MASTER PROJECT PRESENTATION

Once it's complete, the student should use the Recording Studio to **record a presentation about how they programmed their project**! (Make sure the student knows how to use the Record button at the bottom right corner of the project.) They should try to touch on all of the concepts from this course they used to build their game. Optionally, in addition, they can also bring a family member to class to present their project.

Encourage your student to **publish their project** using their Learner Portal (click the Share button at the bottom right corner of the project), and share the link with their friends and family! If you'd like, you can also nominate the project for Juni Project of the Month!
