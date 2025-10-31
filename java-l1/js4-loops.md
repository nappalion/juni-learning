### FOR LOOPS

**Loops** are a way for us to repeat the same piece of code. Show the student an example of a **for loop**: `for (int i = 0; i <= 10; i++) { System.out.println(i); }`.

The first part is the **initialization condition** (`int i = 0`), which sets up our loop variable. The second part is the **termination condition** (`i <= 10`), which must continue to be `true` for the loop to continue. The third part is the **update statement** (`i++`), which updates our variable every time we run through the loop.

Help the student build an understanding of each part of the loop by changing the numbers and the termination condition. How would we only print the numbers up to 5? What about up to 20? How would we start counting at 10? How would we count by 2s? How would we count backward?

### WHILE LOOPS

A **while loop** repeats the code inside of it until its condition is no longer `true`. Show the student an example of a while loop: `int i = 0; while (i <= 10) { System.out.println(i); i++; }`.

Just like with a for loop, we usually have to create a loop variable first. Then, we update this variable inside of the while loop to help us know when the loop should end.

Again, help the student build an understanding of each part of the loop by changing the numbers and the condition. How would we only print the numbers up to 5? What about up to 20? How would we start counting at 10? How would we count by 2s? How would we count backward?

A `while (true) {...}` loop continues to repeat until there is a `break`statement in the body. Show the student how to print the numbers 0 to 10 using this type of while loop.

### JS4 PROJECT 1: LOOPS PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/JS4-Loop-Practice?skipMigration=1>

Using a for loop, print the numbers from 1 to 10.

Using a for loop, print the even numbers from 2 to 10.

Using a for loop, print the numbers from 10 to 1.

Using a for loop (and an extra variable), find the sum of the numbers from 1 to 100.

Now, do all of these problems again with while loops!

**Instructor Note**: You can write out these problems as comments in the student's code. Make up more variations of these problems until they are able to write for and while loops independently.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS4 PROJECT 2: NESTED LOOPS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS4-Nested-Loops?skipMigration=1>

1\. Use a loop to print out the numbers 1 to 12 in one line (you may have to remind the student how to use `System.out.print()`. Then, print out the multiples of 2 up to 24 in one line. Then, print out all the multiples of 3 up to 36 in one line.

2\. What if we wanted to print out all of the multiples, up to 12? Explain to the student how we can nest for loops inside each other. Use a nested for loop to print the 12x12 multiplication table. What would we have to change to print the 20x20 multiplication table?

3\. Use nested loops to print out this pattern:\
\*\
**\
\***\
\*\*\*\*\

---

4\. Use nested loops to print out the pattern in reverse:\
**\***\
\***_\
_**\
\*\*\

-

5\. Use nested loops (and conditionals!) to print out this pattern:\
_----\
-_---\
--_--\
---_-\
----\*

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS4 SUPPLEMENTAL GRAPHICS PROJECT: PAINTBALL

SOLUTION LINK :<https://static.junilearning.com/java1/js4-paintball.java>

Use our knowledge of loops and coordinates to make a diagonal of circles on our canvas. What pattern do the x and y coordinates have to follow?

Now, try to make a diagonal in the opposite direction.

Encourage the student to try switching between for loops and while loops, and to add any other creative features they would like.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

**Note:** This project requires using BlueJ. This is an optional project, feel free to skip this project if your student is not interested in graphics or is not able to install Blue J.

MEDIUM

### JS4 SUPPLEMENTAL PROJECT 1: LETTER SQUARE

SOLUTION LINK :<https://repl.it/@JuniLearning/JS4-Letter-Square?skipMigration=1>

Ask the user for their favorite letter and their favorite number. Print out a letter square with the dimensions they've inputted. For example, if their favorite letter was 'H' and their favorite number was 3, the letter square would be a 3 by 3 square made up of 'H' as shown:\
HHH\
HHH\
HHH

Try doing this project once using for loops and once using while loops!

MEDIUM

### JS4 SUPPLEMENTAL PROJECT 2: CHECKOUT CALCULATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/JS4-Checkout-Calculator?skipMigration=1>

Sheryl's Shoe Shop has hired you to write a program to help them at their checkout register. Your program should keep asking the user for the price of their next item, until the user enters 0. At the end, print out the total of all the prices entered.

CHALLENGING

### JS4 SUPPLEMENTAL PROJECT 3: PYRAMID

SOLUTION LINK :<https://repl.it/@JuniLearning/JS4-Pyramid?skipMigration=1>

Use nested loops to create the following pyramid design made with forward slashes and backslashes.

    /\

//\\
///\\\
 ////\\\\
/////\\\\

Note that in order to print out a single backslash in Java, use `System.out.print("\\")`.
