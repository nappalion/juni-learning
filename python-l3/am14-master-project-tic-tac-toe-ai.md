### INTRODUCTION TO ARTIFICIAL INTELLIGENCE

Do you know what Artificial Intelligence (AI) is? It is when a computer performs tasks as if a human would.

The key to AI is the word *rational*. An AI program should act rationally at whatever task it is supposed to do. Here, we are going to try to make an AI that acts rationally when playing Tic-Tac-Toe.

Artificial Intelligence is a rapidly growing area of computer science with applications not only in playing games but also self-driving cars, automated customer support, etc.

### DEVELOPING TIC TAC TOE AI

How would you design an algorithm that plays tic-tac-toe rationally? Let's think about what kinds of strategies you have for playing tic-tac-toe.

Possible strategies include: 1. Play the center first, then the corners, then the sides. 2. Play a winning move immediately. 3. Block an opponent's winning move immediately.

As you can see, some of these strategies seem obvious, but we still need to tell our AI program to make those moves.

### AM14 PROJECT 1: TIC TAC TOE UI

SOLUTION LINK :<https://repl.it/@JuniLearning/AM14-Tic-Tac-Toe-UI?skipMigration=1>

Let's first develop a UI (User Interface) for our tic-tac-toe project. Show the student the solution. We need to figure out how to print the tic-tac-toe board for the user, and how to encode the board in the program. The AI behaves randomly at this point.

Figure out with the student that a tic-tac-toe board can be represented by a list of lists. For a simple 3x3 board, a 9 item list would suffice, but since the game at hand naturally deals with a grid, let's use a list containing other lists.

Have the student develop a function that prints the board out for the user.

Next, figure out how to have 2 players that alternate moves, updating the game board as you go. For now, create an AI function that determines the computer's move and make it behave randomly.

Finally, figure out how to determine if a game is won, or if a game is a tie.

### AM14 PROJECT 2: TIC TAC TOE AI

SOLUTION LINK :<https://repl.it/@JuniLearning/AM14-Tic-Tac-Toe-AI?skipMigration=1>

Now that we have a user interface, let's build out the AI player.

Think back to your strategies when playing tic-tac-toe. Develop a structured idea for how the AI should "think".

The AI should:

1.  Play a winning move if there is one,
2.  Play a move that blocks a winning move from the opponent, or
3.  Play center if it is open.

To do this, create a function that tests if a move is a winning move. Have the student create a duplicate board each time so the test move does not affect the actual board.

What to do if there are no winning moves to play or block? Should the AI play randomly? Probably not. The AI should choose the center (if open), then the corners (if open), then the sides. This gives a better chance of making the rational move than just a random pick.

### AM14 PROJECT 3: TIC TAC TOE AI TEST

SOLUTION LINK :<https://repl.it/@JuniLearning/AM14-Tic-Tac-Toe-AI-Test?skipMigration=1>

How good is your algorithm? Let's find out. To do so, we will play the AI algorithm against the random player you created earlier. We'll play them against each other 1,000 times and keep track of the results.

Instead of printing who wins, create variables that keep track of the AI's wins, the random player's wins, and ties. Put this in a for loop that runs 1,000 times.

How well does your AI fare against the random player? What situations would the AI fail? How could we improve the AI player?

### AM14 PROJECT 4: ADVANCED TIC TAC TOE AI

SOLUTION LINK :<https://repl.it/@JuniLearning/AM14-Tic-Tac-Toe-AI-with-Forks?skipMigration=1>

In addition to the AI player we've created, there are a few more situations to take care of. Namely, if the AI is faced with a situation where there are two possible winning situations (i.e. a fork) it cannot block both. Thus, our algorithm should play forks when they can, and block forks when they can too.

How do we program a fork? After we check for winning moves and opponent winning moves, we should check to play forks and to block forks. A fork is a move that would result in two potential winning moves - so we can check our win function on moves **after the initial move**. If we keep a count of how many possible wins there are, we can find potential forks.

As a recap, the AI program should:

1.  Play an immediate win
2.  Block an opponent's immediate win
3.  Play a fork
4.  Block an opponent's fork
5.  Play center
6.  Play corners
7.  Play sides

Play this AI against the random player again. Is there an improvement? Does the random player ever win?

**Instructor note**: This version is for advanced students only. It is an extension that is a bit more challenging to grasp, and the AI written for Tic Tac Toe up to this point is sufficient for completing this course.

### MASTER PROJECT PRESENTATION

Once it's complete, the student should use the Recording Studio to **record a presentation about how they programmed their project**! (Make sure the student knows how to use the Record button at the bottom right corner of the project.) They should try to touch on all of the concepts from this course they used to build their game. Optionally, in addition, they can also bring a family member to class to present their project.

Encourage your student to **publish their project** using their Learner Portal (click the Share button at the bottom right corner of the project), and share the link with their friends and family! If you'd like, you can also nominate the project for Juni Project of the Month!
