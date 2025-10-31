### FUNCTIONS

**Instructor Note**: This is a particularly good module to create Custom Project (a blank project) with reference code for the student as you explain functions. To create a Custom Project, have the student click on the Projects dropdown in the My Code navigation, and then scroll down to "Create a new custom project." Name the custom project something along the lines of Functions Reference Code.

A **function** is a reusable piece of code that performs a certain set of instructions. Some functions that we have been using already are `input(prompt)`, `print()`, and `str()`. Functions are generally made up of a few parts: the function name, the parameter list, the function body, and a return statement.

The function name is what we use in our program to call our function. It's generally best practice to make the function name describe what the function does.

Often we would like to fine-tune the behavior of a function by "feeding" it information. These values that we pass into the function are called **arguments**.

The **parameters** of a function are special variables that "live" inside of a function. These variables are assigned the values of the arguments that we pass into the function.

Code that is located outside of the function is not able to see inside the function, so the parameter names do not need to match the names of the variables that we pass into the function.

The instructions that we write inside of the function are called the **function body**. These instructions can use the function's parameters to determine their behavior, such as how many times a loop is run, how much a variable is increased by, etc.

Walk your student through the process of writing a function called `repeatPrint` that takes in a string and a number `n`, and then prints that string `n` times.

Any time that we tell the computer to run the instructions inside of our function is a **call** to the function. When a function is called, the program jumps to the function's definition, runs the instructions, and then jumps back to where the function was called.

When the program jumps back to where the function was called, we will frequently want to send a value with the program, rather than simply performing some instructions with nothing to show for it. To send a value back to where the function was called, we can use a `return` statement.

Work with your student to adjust the `repeatPrint` function so that it also returns the total number of characters that were printed out (excluding the newline character). For example, `repeatPrint("Hello World!", 5)` would print "Hello World!" five times, as well as return 60 (since `len("Hello World!") == 12`, and `12 * 5 == 60`).

### PS5 PROJECT 1: FUNCTIONS PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Functions-Practice?skipMigration=1>

**Instructor Note**: Have your student describe the purpose of each function in their code, in terms of the inputs, for practice with commenting.

Write a function that takes in two numbers and returns their sum.

Write a function that takes in two numbers and returns their difference.

Write a function that takes in three numbers and returns the product of the numbers.

Write a function that takes in two numbers and returns their average. (You may have to discuss how to calculate an average of two numbers.)

Write a function that takes in a number and returns its factorial. (You may have to explain factorials.)

Challenge: Write a function that takes in a base and a power and returns the value of the base raised to that power.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PARAMETER TRACING

PROJECT LINK:<https://repl.it/@JuniLearning/PS5-Parameter-Tracing?skipMigration=1>

In this project, open up the provided code for the student and work with the student to figure out what will print out each time.

In going through each answer, the main concepts to emphasize are: the importance of the order of variables as parameters in functions, the difference in variable scope outside and inside a function, and that functions can be called inside of other functions. After you have a guess for each answer, you can uncomment that print statement to double check.

At the end, ask the student to summarize what they learned about these key concepts.

### PS5 PROJECT 2: COIN FLIPPER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Coin-Flipper?skipMigration=1>

Show the student the Coin Flip demo. First, we're going to write a function `flipCoin()` that returns either heads or tails. Then, we'll call this function many times and tally up the results!

How do we have `flipCoin()` either return heads or tails? We have the computer pick a random number between 0 and 1! The student should remember how to use the `random` module from the previous course. Have them complete and test out the function.

Now, let's flip our coin 1000 times and tally up the number of heads we get and the number of tails we get! How are we going to do this?

Finally, let's print out the percentage of heads and the percentage of tails we got. How are we going to do this?

What percent do we approximately expect for heads or tails each time? What happens if we decrease the number of flips to 100, or 10, or 5? Why do the percentages vary more?

Bonus: Modify the project so that two coins are flipped and we print out the number of head-head, head-tail, and tail-tail combinations!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS5 PROJECT 3: DICE ROLLER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Dice-Roller?skipMigration=1>

Show the student the Dice Roller demo. In this project, we simulating rolling two dice and keeping track of the sums. After completing Coin Flip, see if they can work on this project more independently.

What do you notice about the distribution of sums? Discuss why the middle numbers occur more frequently.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS5 SUPPLEMENTAL PROJECT 1: SQUAWKA ZILLY FLOOG

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Squawka-Zilly-Floog?skipMigration=1>

Your friend, a mathematician, needs your help solving some complex math problems. She needs you to write some functions (the computer science kind) to calculate the results of several mathematical functions. The functions should compute the result and return it. Please program the following functions.

**zilly(x)** should take in a number x and return the value of 2\*x+1

**floog(x)** should take in a number x and return the value of x*x - 6*x + 12

**squawka(x)** should take in a number and return the value of 2*zilly(x) + 3*floog(x)

MEDIUM

### PS5 SUPPLEMENTAL PROJECT 2: JUNI LATIN

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Juni-Latin?skipMigration=1>

Write a function that translates a word into Juni Latin (a simplified version of Pig Latin). The rules for translation are: add the first letter of the word and the suffix "ay" to the end of the original word to create the Juni Latin word! Using this function, ask the user for a word and output its Juni Latin translation.

MEDIUM

### PS5 SUPPLEMENTAL PROJECT 3: NUMBER GAMES

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Number-Games?skipMigration=1>

1\. Write a function `isEven()` that returns True if the input number is even and False if the input number is odd. Use this function to print all of the even numbers between 1 and 50.\
2\. Write a function `isOdd()` that returns True if the input number is odd and False if the input number is even. Use this function to print all of the odd numbers between 1 and 50.\
3\. Write a function `isOdd2()` that only uses the `isEven()` function in its implementation. Use this function to print all of the odd numbers between 1 and 50.\
4\. Write a function `isMultiple7()` that returns True if the input number is a multiple of 7 and False otherwise. Use this function to print all of the multiples of 7 between 1 and 50.\
5\. Write a function `isMultiple14()` that returns True if the input number is a multiple of 14 and False otherwise. Use this function to print all of the multiples of 14 between 1 and 50.\
6\. Write a function `isMultiple14v2()` that only uses the `isEven()` and `isMultiple7` functions in its implementation. Use this function to print all of the multiples of 14 numbers between 1 and 50.\
Challenge: Write a function `isPrime()` that returns True if the input number is a prime number and False otherwise. Use this function to print all of the prime numbers between 1 and 50.

MEDIUM

### PS5 SUPPLEMENTAL PROJECT 4: DEBUGGING FUNCTIONS

PROJECT LINK:<https://repl.it/@JuniLearning/PS5-Debugging-Functions?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS5-Debugging-Functions-Solution?skipMigration=1>

Your friend, Kant D. Bugg, is learning how to use functions and wrote a script to play a guessing game against the computer. Unfortunately, his script has some bugs in it. Help Kant find the bugs and get his script running!

Each time you run the code, read the error messages in the console. Each message will tell you which line to look for a bug, and even give you a hint about what the bug is. After you find and fix the bug, run the code again. Read the new error message and find the next bug, until the program runs fully! If you can't remember how to fix a certain line of code, look at one of your past projects for an example.
