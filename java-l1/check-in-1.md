### CHECK-IN #1: VARIABLES AND STRINGS

**Variables-1,2**: What is a variable? Store the integer 20 in a variable called `num`. Store the decimal number 3.14 in a variable called `pi`. Store the boolean value `true` in a variable called `isHot`.

**Variables-3**: Print one of the variables you just initialized.

**Variables-4**: What's the difference between `System.out.print` and `System.out.println`?

**Variables-5**: Store the string "food" in a variable called `word`. How is a string different from the previous variables that you created?

**Variables-6**: Ask the user to guess an animal, and then guess the color of that animal. Store each of those values in a variable.

**Variables-7**: Print the first letter in the animal that the user guessed.

**Variables-8**: Print the number of letters in the color that the user guessed.

**Variables-9**: Print a statement that tells the user what animal and color they guessed. (Make sure there's a space between the color and animal!)

### CHECK-IN #1: CONDITIONALS

**Conditionals-1**: What is a conditional statement? Can you think of a conditional statement in real life?

**Conditionals-2**: Using the guesses that we asked the user for above, we want to check if the user guessed correctly! First we'll check if the user guessed a dog. If the animal they guessed was a dog, tell the user "Dogs rule!"

**Conditionals-3,4,5,6**: Next, let's tell the user whether they got the right answer of a black cat! Print "Correct answer!" if the guessed animal is a cat and the guessed color is black, print "Almost there!" if the guessed animal is a cat or the guessed color is black, and print "Incorrect answer :( " if the user guessed neither correctly.

**Conditionals-7**: Do you remember what a nested if statement is? How would you change part of the above problem to include a nested if statement? Print "Correct answer!" if the animal is a black cat, print "Right color! Wrong animal!" if the user guessed black as the color but the wrong animal, print "Right animal! Wrong color!" if the user guessed cat but a color that isn't black, and print "Incorrect answer :(" if the user guessed neither correctly.

### CHECK-IN #1: LOOPS

**Loops-1**: What is a loop? What do we use loops for?

**Loops-2**: What is the difference between a for loop and a while loop?

**Loops-3**: Print the numbers 0 to 9 using a for loop. Print the numbers 20 to 10 using a for loop. Print all of the even numbers between 12 and 28 using a for loop.

**Loops-4**: Print the numbers from 0 to 20 using a while loop. Print the even numbers from 34 to 10 using a while loop

**Loops-5**: How do we know when to use nested loops?

**Loops-6**: Use nested loops to print out a 5x5 multiplication table.

**Loops-7**: In the nested loops you just wrote, how many total times does the inner print statement run?

### CHECK-IN #1: ADDITIONAL PRACTICE PROJECT

PROJECT LINK:<https://repl.it/@JuniLearning/JS-Check-in-1-Additional-Project-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/JS-Check-in-1-Additional-Project?skipMigration=1>

This is an optional practice project provided to the instructor in case you need extra material during the check-in, or would like something to assign for homework. You can also assign a supplemental project from one of the modules covered in this review session.

Ask the user for a row and column number (this code has been provided in the starter project). Print out a grid where there are O's filling the rows and columns specified by the user's input, but an X at the entered coordinate. The rows and columns are not zero-indexed, meaning that the first row is row 1, not row 0.

For example, if the user entered 7 and 2, the output should look like this:

-O--------
-O--------
-O--------
-O--------
-O--------
-O--------
OXOOOOOOOO
-O--------
-O--------
-O--------

In this project, the student will need to check multiple conditions to determine which symbol to print. This can be accomplished by using `&&` and `||`, or by using nested conditional statements.
