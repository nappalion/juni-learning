### CONDITIONALS

Can you tell me what a conditional statement is? It's an `if-then` statement that tells the program to do something only if the condition is true.

Show the student an example of an if statement in Python (e.g. `if 1+1==2:`).

What about an if-else statement? An if-else statement does something **if** the condition is true, and does something **else** if the condition is not true.

Show the student an example of an if-else statement.

Also, show the student an example an if-else statement with multiple conditions, i.e. `if... elif... elif... else`.

What if we want to use multiple conditions with `and` or `or`. Have the student add this to the example.

### PS4 PROJECT 1: ROCK, PAPER, SCISSORS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Rock-Paper-Scissors?skipMigration=1>

Code a two-player Rock, Paper, Scissors game. First, set up the `player1`and `player2` variables to be `rock`, `paper`, or `scissors`. Then, print out "Player 1 wins," "Player 2 wins," or "It's a tie."

As a reminder, the rules of Rock, Paper, Scissors are: rock beats scissors, scissors beats paper, and paper beats rock.

Come up with two possible solutions: one with an extended `if... else if... else` statement, and one with nested `if` statements.

Bonus #1: At the end of each game, ask the user if they would like to continue playing (Y or N) and repeat the game if they decide to continue.

Bonus #2: Create a new version of this game where two computers play against each other. (Hint: You can use random numbers to represent rock, paper, and scissors.) After 1000 games, print out the number of times CPU 1 won, the number of times CPU 2 won, and the number of ties.

Bonus #3: Update the game so that it checks for invalid inputs and handles them appropriately.

**Instructor Note**: To hide the input given by the user (to make the player's selection a secret), one possible approach is to `import getpass` at the top of the project, and then to use `getpass.getpass()` rather than `input()`. This will hide what the user enters into the console.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS4 PROJECT 2: FIZZBUZZ

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-FizzBuzz?skipMigration=1>

Write a program that prints the numbers 1 through 50. However, the program should print "Fizz" instead of the number if the number is a multiple of 3, and "Buzz" if the number is a multiple of 5. If it is a multiple of 3 and 5, the program should print "FizzBuzz."

Make sure to show the student the `%` (mod) function.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS4 PROJECT 3: CREDIT CARD VALIDATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Credit-Card-Validator?skipMigration=1>

Every time a credit card is used, an algorithm is used to make sure that the credit card number is valid. A simplified version of this algorithm is as follows: add up all of the digits of the card number, but add every other digit twice (for example, with the number 6386, we would get `6*2 + 3 + 8*2 + 6 = 37`). If that sum is a multiple of 10, the credit card is valid! Write a program that asks the user for a credit card number, and then uses the described process to determine if the inputted number is valid or not.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS4 SUPPLEMENTAL PROJECT 1: CARNIVAL STRENGTH TESTER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Carnival-Strength-Tester?skipMigration=1>

At the carnival, there is a game where the player strikes a pad with hammer as hard as they can, bouncing a puck in the air. The game measures how high the puck flies, and the player wins a prize based on how high they can make the puck go. Ask the user to enter in how far the puck flew (in inches), and based on what is entered, print out the prize they won! Make sure there are at least four different possible prizes.

MEDIUM

### PS4 SUPPLEMENTAL PROJECT 2: TEST STATISTICS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Test-Statistics?skipMigration=1>

Five students recently took an exam in their AP Computer Science course. The teacher would like to give the students feedback on how they all scored; specifically, she would like to tell the students the highest score, the lowest score, and the average score. The user will enter each of the five scores, and your program should print out the highest score, the lowest score, and the average score.

MEDIUM

### PS4 SUPPLEMENTAL PROJECT 3: RELAY RACE STATISTICS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Relay-Race-Statistics?skipMigration=1>

A team just ran a 4x400 relay race, in which each of 4 runners ran one 400m lap around the track, and they recorded their individual times. Write a program that prompts each member of the team for their time (in seconds). Print out the average time for each lap. Then, use conditionals to print out whether each runner was faster, slower, or the same as the average pace.

CHALLENGING

### PS4 SUPPLEMENTAL PROJECT 4: JOE'S DONUTS OPENING DAY

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Joes-Donuts-Opening-Day?skipMigration=1>

It's Opening Day at Joe's Donuts, and Joe has some special deals for his first customers. Your program should ask the user which number customer they were and then notify them of which deals they're being offered. Here are the rules for today:

- His first customer will receive free donuts for a year
- His first 12 customers will receive a dozen free donuts today (the first customer gets both free donuts for a year and an immediate dozen, so they should be notified of both)
- His first 200 customers can purchase their first dozen donuts for $1, but because customers #1-12 already received the first dozen for free, they should not be notified of this deal (it's really for customers #13-200)
- Customer #144 wins free donuts for a month (144 is Joe's favorite number) and should not be notified of the dozen donuts for $1 either
- Customers #201-500 can purchase their donuts for half price
- Everyone else can take advantage of Joe's last opening day offer: buy two donuts, get the third free - only show this notification to people who haven't received any other offers
- Every single customer should be notified of a year-round deal they can share with their friends: buy a dozen donuts, get the 13th free!

MEDIUM

### PS4 SUPPLEMENTAL PROJECT 5: NUMBER GUESSER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Number-Guesser>

Program a number guessing game, in which the computer picks a random number from 1 to 50 and the user tries to guess the number. The computer should tell the user whether their guess was too low or too high, and at the end it should print the number of guesses it took to get to the correct number.

Note: To have the computer pick a random number, import the `random`module at the beginning of your program, and then `randNum = random.randint(1,50)` will save a random number between 1 and 50 in `randNum`.

MEDIUM

### PS4 SUPPLEMENTAL PROJECT 6: DEBUGGING CONDITIONALS

PROJECT LINK:<https://repl.it/@JuniLearning/PS4-Debugging-Conditionals?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS4-Debugging-Conditionals-Solution?skipMigration=1>

You and your friend, Kant D. Bugg, went to the arcade and won some tickets. The tickets can be exchanged for several different prizes, with the prices for each posted. Kant wrote a script to help you figure out what to buy, but the script seems to have some bugs and is producing incorrect results. Help Kant debug the script so you can figure out what prizes to buy with your tickets!
