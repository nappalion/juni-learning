### TIME MODULE

Show the student the Type Racer demo first. Discuss what new functionality we see in this game that we haven't learned about before (i.e. pausing in our program and keeping track of time!).

The `time` module in Python is going to help us do these things. First, show the student how `time.sleep()` works.

Then, have the student try printing out `time.time()`. This is a way of keeping track of the exact moment in time, called Unix time. Unix time is the number of seconds that have elapsed since January 1, 1970.

Challenge the student to figure out how to create a program that prints "Starting timer!", sleeps for 3 seconds, and then prints out the amount of time that has elapsed.

### PS12 PROJECT 1: TYPE RACER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS12-Type-Racer?skipMigration=1>

Since the student has already seen the demo, together, start writing out the different steps for building the program, as comments in the student's code. We've provided some example steps below. Do *not* provide these steps directly to the student - the process of coming up with the steps themselves is just as critical as writing the actual program.

1\. Create a list of the different possible sentences the user has to type.

2\. Print out the instructions and tell the user to press Enter to play. Count down until they should start typing!

3\. Print out a random sentence from the list and start timing the user.

4\. Once the user is done typing, check to see if the user typed in the sentence correctly. Keep prompting the user for input as long as they typed in the sentence incorrectly.

5\. Once the user gets it correct, print out how many seconds it took.

Bonus #1: Come up with some way to measure how accurate the typing was and give the user their score at the end. One idea is to show the student how to use `split()` to split the typed sentence into a list of words and the original sentence into a list of words. Then, convert each list into a set, and calculate what percentage of the words in the original sentence were typed by the user.

Bonus #2: Make the game multiplayer. Have the program ask for each player's name before they start and print out the results at the end!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS12 SUPPLEMENTAL PROJECT 1: REVIEW SENTIMENT

PROJECT LINK:<https://repl.it/@JuniLearning/PS12-Review-Sentiment-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS12-Review-Sentiment?skipMigration=1>

Ask the user to enter in a review (of a book, product, movie, etc). Calculate the percentage of positive words and the percentage of negative words in the review. Based on this, decide whether the review is overall positive or negative!

Note: To split up a string `review` into its words, use `review.split()`, which will create a list of the words in the string.

CHALLENGING

### PS12 SUPPLEMENTAL PROJECT 2: EVIL WHEEL OF FORTUNE

PROJECT LINK:<https://repl.it/@JuniLearning/PS12-Evil-Wheel-of-Fortune-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS12-Evil-Wheel-of-Fortune?skipMigration=1>

Evil Wheel of Fortune is just like regular Wheel of Fortune, but with a twist: the computer cheats to make the game as hard as possible!

Make sure that your student understands how the computer "cheats". Remember: the computer never picks a secret word. Instead, it maintains a list of possible words that it modifies to dodge the user's guesses.
