### FOR LOOPS

**Instructor Note**: Whenever you are introducing a new concept in this course, have the student create a Custom Project (a blank project) with reference code. To create a Custom Project, have the student click on the Projects dropdown in the My Code navigation, and then scroll down to "Create a new custom project." Name the custom project something along the lines of For Loops Reference Code.

Can you tell me what a loop is? It's a way to repeat the same piece of code.

The student should already know how to create a for loop, but may not be familiar with the increment variable `i`. Show the student how to print the numbers 0-9 with `for i in range(10):`. Note that `range(10)` goes from 0 to 9 (which has 10 numbers).

What if we want to loop starting from a number other than 0? Then we can use `range(5,10)`. Note that this prints the numbers 5 to 9, not 5 to 10.

What if we want to print every third number? Have the student try using `range(0,10,3)` in a loop.

Have the student do a few more examples, e.g. print the numbers 10-0 backwards, print the perfect squares of the numbers 1-50.

### WHILE LOOPS

**Instructor Note**: Again, have the student create a Custom Project (a blank project) with reference code. To create a Custom Project, have the student click on the Projects dropdown in the My Code navigation, and then scroll down to "Create a new custom project." Name the custom project something along the lines of While Loops Reference Code.

This reminder will not be present for every concept in the curriculum, but remember to have the student create this reference file so they have it as a resource for their homework and future review. They can always reference the videos in the course as well.

Can you tell me what a `while` loop is? It's still a way to repeat the same piece of code, but instead of counting the number of times it should repeat, it keeps repeating until the condition is no longer true.

Show the student how to print the numbers 0-9 with `while x < 10:` and incrementing `x` in the loop.

Also show the student how to print the numbers 0-9 with a `while True:`loop. Explain when and why `break` is needed. (You can give a little preview of if statements here, although we will cover them in more detail in PS4. Students who have completed Python Level 1 should already be familiar with this concept.)

### PS2 PROJECT 1: CRAZY NAMETAGS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Crazy-Nametags?skipMigration=1>

Ask the user for their name.

Using a for loop, print out every letter in the name.

Using a for loop, print out every other letter in the name.

Using a for loop, print out every letter in the name backward.

Using a while loop, print out every letter in the name.

Using a while loop, print out every other letter in the name.

Using a while loop, print out every letter in the name backward.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS2 PROJECT 2: CHANGE MACHINE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Change-Machine?skipMigration=1>

Show the student the Change Machine demo. While many students may want to approach this with division, discuss how to code this using while loops.

Ask the user to type in how much money they have (in cents), and then print out `You can have __ quarters.` You may have to guide the student toward thinking about using a variable to keep track of the number of quarters and which condition to check in the while loop.

Ask the user to type in how much money they have (in cents), and then print out `You can have __ quarters and __ dimes.`

Ask the user to type in how much money they have (in cents), and then print out `You can have __ quarters, __ dimes, __ nickels, and __ pennies.`

**Instructor Note**: It's important to take in the amount of money in cents here (and convert it to an integer), otherwise there are floating-point precision errors that come with working with floats.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS2 SUPPLEMENTAL PROJECT 1: INTEREST AGGREGATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Interest-Aggregator?skipMigration=1>

To show the power of compounding interest, write a program that asks the user for the balance in their bank account, and then print out their starting balance, in addition to what their balance will be after 1 year, 2 years, up to 20 years. The program should store the interest rate in a variable - start with the interest rate set to 1%, and experiment with changing it to see how it affects the balance over time.

To print out a float (decimal) rounded to two decimal points, use `str("%.2f" % num)`, where `num` is the variable that stores the float.

MEDIUM

### PS2 SUPPLEMENTAL PROJECT 2: PASSWORD GUESSER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Password-Guesser?skipMigration=1>

Write a program where the correct password is saved as a string in a variable in the code, and the user has to continuously guess until they get the correct password. Once the user guesses correctly, print the number of guesses it took!

CHALLENGING

### PS2 SUPPLEMENTAL PROJECT 3: FOR LOOP FUN

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-For-Loop-Fun?skipMigration=1>

Use a nested for loop to print out each of the blocks of numbers below!

Note: To print something without a newline at the end in Python, use `print("Hello", end="")`.

Part I:\
12345\
12345\
12345\
12345\
12345

Part II:\
54321\
54321\
54321\
54321\
54321

Part III:\
12345\
23456\
34567\
45678\
56789

Part IV:\
1\
12\
123\
1234\
12345

Part V:\
12345\
1234\
123\
12\
1

MEDIUM

### PS2 SUPPLEMENTAL PROJECT 4: CALENDAR MACHINE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Calendar-Machine?skipMigration=1>

Ask the user to type in a number of days. The program should print out the number of years, months, weeks, and days this is equal to.

CHALLENGING

### PS2 SUPPLEMENTAL PROJECT 5: DOUBLE OR NOTHING

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Double-or-Nothing?skipMigration=1>

Program the game Double or Nothing! The user should start with $10 and be given the option to walk away or play double or nothing with all of their money. If they play, then simulate a coin flip, where heads doubles their money and tails means they lose it all. Keep playing until the player either walks away or loses!

**Note**: To have the computer simulate a coin flip, have it pick a random number, either 0 or 1. To do this, import the random module at the beginning of your program, and then `randNum = random.randint(0,1)` will save a random number, either 0 or 1, in `randNum`.

WARMUP

### PS2 SUPPLEMENTAL PROJECT 6: DEBUGGING LOOPS

PROJECT LINK:<https://repl.it/@JuniLearning/PS2-Debugging-Loops?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Debugging-Loops-Solution?skipMigration=1>

Your friend, Kant D. Bugg, is learning how to use for loops and while loops and wrote a program to simulate a rocketship launch. His code contains some bugs, and he needs your help to debug it. Help Kant debug his code and get the rocketship launch simulator working! Remember to read Kant's comments so you know what each piece of code is supposed to do.

Each time you run the code, read the error messages in the console. Each message will tell you which line to look for a bug, and even give you a hint about what the bug is. After you find and fix the bug, run the code again. Read the new error message and find the next bug, until the program runs fully! If you can't remember how to fix a certain line of code, look at one of your past projects for an example.

MEDIUM

### PS2 SUPPLEMENTAL PROJECT 7: MULTIPLICATION TABLES

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Multiplication-Tables?skipMigration=1>

The ultimate test of whether you truly know your multiplication tables: write a program to print the whole thing out! Use nested loops to print out all the possible combinations to multiply the numbers between 1 and 12 together, following the format below:\
1 x 1 = 1\
1 x 2 = 2\
...\
1 x 12 = 12\
2 x 1 = 2\
2 x 2 = 4\
...\
2 x 12 = 24\
...\
12 x 11 = 132\
12 x 12 = 144

CHALLENGING

### PS2 SUPPLEMENTAL PROJECT 8: JUNI ARCHERY

SOLUTION LINK :<https://repl.it/@JuniLearning/PS2-Juni-Archery?skipMigration=1>

Welcome to Juni's premier archery competition! You will be competing to see how many bullseyes you can hit, across 5 rounds of bowmanship. In each of these 5 rounds, you will fire 3 arrows. With every shot, you have a 1 in 3 chance to hit the bullseye; use the "random" module to determine whether or not you hit the bullseye.

For each shot, print out the round number and the shot within that round, followed by an "X" if you made the shot or an "O" if you missed. For example, if you missed your first two shots, the program should print out:\
Round 1, arrow 1: O\
Round 1, arrow 2: O

Lastly, count the total number of bullseyes you hit and display this number at the end.

**Instructor Note**: An element of suspense can be added by inserting a dramatic pause between each round (or between each arrow). This can be done by placing `import time` at the top of the file, and then using `time.sleep(1)` wherever you would like a 1 second pause. `time.sleep(#)` is covered more in depth later in the course, so this is an optional extension.
