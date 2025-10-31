### PS13 PROJECT 1: WORDSMITH

PROJECT LINK:<https://repl.it/@JuniLearning/PS13-Wordsmith-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS13-Wordsmith?skipMigration=1>

Show the student the demo. Start thinking about the order of the different steps we'll need to take in our program. We'll also want to think through the types of data structures we'll want to use to store different variables, and where we'll want to use loops or conditionals.

For this project, starter code should be automatically loaded into My Code for this project. The starter code provided reads in a list of about 37,000 valid English words into the `validWords` list.

Together, start writing out the different steps for building the program, as comments in the student's code. We've provided some example steps below. Do *not* provide these steps directly to the student - the process of coming up with the steps themselves is just as critical as writing the actual program.

1\. Create a set of 7 random letters. (You may need to review the ciphers projects for `ord()` and `chr()`.)

2\. Print out the instructions and and tell the user to press Enter to play. Count down until the game starts!

3\. Print out the 7 letters.

4\. Ask the user to type in a word. Make sure to test that all of the letters are valid letters, that the word is a valid word, and that the word hasn't already been guessed.

5\. If the word is valid, add the number of letters in the word to the score. Tell the user it was a valid word and print out the score.

6\. If the word is invalid, tell the user it was an invalid word and print out the score.

Repeat steps 4-6.

Bonus #1: Change the scoring system so that the user gets more points for longer words. For example, 1 point for 1-letter words, 2 points for 2-letter words, 3 points for 3-letter words, 5 points for 4-letter words, 8 points for 5-letter words, etc.

Bonus #2: Allow the user to end the game whenever they'd like to and start a new game. Keep track of the high score!

Bonus #3: Make it so that the list of 7 random letters always contains at least two vowels.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS13 SUPPLEMENTAL PROJECT 1: TYPEWRITER MONKEYS

PROJECT LINK:<https://repl.it/@JuniLearning/PS13-Typewriter-Monkeys-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS13-Typewriter-Monkeys?skipMigration=1>

100 monkeys are wreaking havoc on your keyboard by mashing the keys randomly! Magically, they are only hitting the keys with letters on the keyboard. You become interested in measuring how long they will need to type for before they accidentally type out a valid three-letter word. Write a program that keeps track of the string they have typed out and continuously checks for whether the last three letters they've typed form a valid three-letter word. Print out this word once they do so!

CHALLENGING

### PS13 SUPPLEMENTAL PROJECT 2: ADVANCED TYPEWRITER MONKEYS

PROJECT LINK:<https://repl.it/@JuniLearning/PS13-Typewriter-Monkeys-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS13-Advanced-Typewriter-Monkeys?skipMigration=1>

The 100 monkeys are again wreaking havoc on your keyboard! This time, you would like to measure how long they will need to type before they accidentally type out a valid n-letter word. Write a function that takes in `n` and continuously prints out what they have typed so far and checks for whether the last n letters they've typed form a valid n-letter word. Try calling this function for different values of n and observe what happens as n increases.
