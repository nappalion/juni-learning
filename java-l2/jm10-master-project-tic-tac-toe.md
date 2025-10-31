### JM10 MASTER PROJECT: TIC TAC TOE

SOLUTION LINK :<https://static.junilearning.com/java2/jm10-tic-tac-toe.java>

Explain to the student that we are going to program Tic Tac Toe. There will be a 3x3 grid on the screen. The first open square that is clicked will be marked with an X, then the next open square that is clicked will be marked with an O, and this will continue until either there is a winner or a tie! (Or even better, share your screen and demo the game.)

Have the student think about the overall structure of the code we'll need for this game, which global variables we will need, and which logic should go into which methods. They can write out some notes in pseudocode and set up the template with the necessary methods. The student should work on this project as independently as possible.

Try to build the project incrementally with thorough testing, as we have learned. First, draw the 3x3 grid. Then, handle clicks on the board and update the grid array properly, working through the math to translate the click coordinates to the correct position in the 3x3 grid. (Note that this code is placed in `mousePressed()` instead of `mouseClicked()` because it increases the program's responsiveness to clicks.) Finally, check for a win or tie, and don't allow any more Xs or Os to be placed after there is a win or a tie.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
