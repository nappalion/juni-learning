### RANDOM NUMBERS & LETTERS

Today, we're going to learn how to use Java to generate a random number or letter. Have the student print out the result of `Math.random()`. What do you think this does? It always picks a number between 0 and 1. (To be specific, it is inclusive of 0 but exclusive of 1, which means it will never print out 1 exactly.)

What if we want a random number between 0 and 10? What should we do to the result of `Math.random()`? We should multiply it by 10.

What if we want the number to always be an integer? Show the student how to use `(int)` to cast (or convert) our number to an integer.

What if we want a random number between 5 and 15? What should we do to the result of `(int)(Math.random()*10)`? We should add 5 to it.

Use what we have just learned (and loops) to print out ten random integers between 0 and 20.

Now, print out five random integers between 1000 and 2000. Make up more similar exercises for the student as necessary.

In order to learn about how to generate random letters, we have to learn about ASCII. **ASCII** is a language in which every possible letter (or character) is represented by a number. This standard ensures that computers can communicate to each other about characters properly. You can show the student an ASCII table online. For example, the letter `a` is 97 in ASCII, the letter `A` is 65, and the character `space` is 32.

This means in order to generate a random lowercase letter, we have to generate a random integer between 97 (which is ASCII for **a**) and 122 (which is ASCII for **z**). Have the student write the code to do this and store the integer in a variable.

Now, we just need to cast that number to a `char`, just like how we learned to cast to an integer.

Use what we have just learned (and loops) to print out five random lowercase letters.

Write a program that prints out 100 random 3-letter "words" (which are just random combinations of random letters). It will be fun to see how many of these form real words!

### JS5 PROJECT 1: LETTER GUESSER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS5-Letter-Guesser?skipMigration=1>

Have the computer pick a random lowercase letter. Ask the user to guess the letter. Keep asking until the user guesses correctly. At the end, print out how many guesses it took for the user to guess the letter correctly.

One tricky thing in this project is that we are storing our letter as a `char`, and when we call `in.nextLine()` to read in the user's guess, it reads in a `String`. Show the student how to use `line.charAt(0)` to get the character out of the user's input.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS5 PROJECT 2: MATHEMATICAL CHALLENGES

SOLUTION LINK :<https://repl.it/@JuniLearning/JS5-Mathematical-Challenges?skipMigration=1>

1\. Write a program that prints the numbers 1 through 50. However, the program should print "Fizz" instead of the number if the number is a multiple of 3, and "Buzz" if the number is a multiple of 5. If it is a multiple of 3 and 5, the program should print "FizzBuzz." (You may need to show the student how to use the mod (`%`) operator.)

2\. Write a program that creates an integer variable called `x` and prints out all of the factors of `x`. Your program should work no matter what value `x` is set to, up to 1000. (You may have to review with your student what a factor of a number means.)

3\. Write a program that creates a String variable called `word` and prints out the word in reverse. Your program should work no matter what word `word` is set to.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS5 SUPPLEMENTAL PROJECT 1: NUMBER GUESSER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS5-Random-Number-Guesser?skipMigration=1>

Program a number guessing game! Ask the user for a minimum and maximum possible value for the secret number. Then, randomly choose a number in this range. Have the user keep guessing numbers, telling them whether their number is too low or too high, until they guess the random number. Once they guess, tell them how many tries it took them to guess.
