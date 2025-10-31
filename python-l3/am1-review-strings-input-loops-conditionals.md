### VARIABLES, STRINGS, AND INPUT

Do you know what a variable is? A **variable** is used to store something that changes - it can store any type of data, like a number or some words (i.e. a string).

**Strings** are groups of characters (including letters, numbers, symbols, and whitespace), and are differentiated from the actual code (for, if, else, etc) by "quotes". Just like numbers, we can store them in variables (though hold off on this until after the first exercise).

Just like we can add numbers, we can add strings too! It would work how you might guess: it simply glues the second string after the end of the first. For example, "dog" + "house" = "doghouse" (note that there is no space).

Use a variable named x to store the string "Hello world", and then print that string.

To get individual characters in a string, we use `x[i]`, where i is an index position with `i = 0` being the first position.

To ask the user for input, use `input("prompt")`. This will make the computer ask the user for input. However, we need to make sure we store the result of the input in a variable.

### AM1 PROJECT 1: MAD LIBS

SOLUTION LINK :<https://repl.it/@JuniLearning/AM1-Mad-Libs?skipMigration=1>

Do you know what a Mad Lib is? Show the student this [example of a Mad Lib](http://www.madtakes.com/libs/176.html).

Create your own Mad Lib by asking the user for any number of nouns, adjectives, verbs, or other types of words. Ask for at least five words. Then, print the Mad Lib with these words filled in!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### LOOPS

A **for-loop** is a counter-controlled loop. It repeats for a predetermined amount of time, and must always terminate.

Show the student how to print the numbers 0-9 with `for i in range(10)`.

A **while loop** is still a way to repeat the same piece of code, but instead of counting the number of times it should repeat, it keeps repeating until the conditional statement is no longer true.

Show the student how to print the numbers 0-9 with `while x < 10` and incrementing x in the loop.

Also show the student how to print the numbers 0-9 with a `while True`loop. Explain when and why `break` is needed.

### CONDITIONALS

Conditionals are a very important concept in Computer Science. It directs the flow of a program: up until now, every single line of code was executed from the beginning to the end of the program. Conditionals allow only certain parts of the code to execute, meaning the computer makes a decision based on the information it has.

Let's do an example: say we have the user input a number variable called x, and we want to print "big" if it's larger than 10, and otherwise print "small". Show the student the `if` and `else` statements, and the condition must evaluate to a boolean (remind them that `==`, `>`, `>=`, etc. all return boolean values). What happens if we replace the conditional with the value `True` (a boolean)? What if we replace it with `False`?

Ask the student to write some additional conditional statements to achieve the following:

- If x is bigger than 10, print "big".
- If x is bigger than 50, print "HUGE".
- If x is bigger than 100, print "H U M O N G O U S".
- Otherwise, print "small".

The student may realize that a number like 200 would print all 3 (big, huge, humongous), or that a number like 75 would print big, HUGE, and small. Do we want multiple words being printed out, or just one?

The `elif` statement takes a boolean just like `if`; however, a chain of `elif` will make sure only one of the statements will execute. So, if we replace all the `if` (except the first!) with `elif` then try again, only one thing should be printed.

### AM1 PROJECT 2: JUNIAN LANGUAGE VERIFIER

SOLUTION LINK :<https://repl.it/@JuniLearning/AM1-Junian-Language-Verifier?skipMigration=1>

Write a program that takes in an input string from the user and outputs whether or not it's a valid word according to the Junian Language.

A string is valid in Junian if:

- It has an even amount of characters.
- It contains at least 2 vowels.
- The first letter is different from the last letter.
- For example, "Juni" is valid in Junian.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM1 PROJECT 3: JUNI ASSISTANT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM1-Juni-Assistant?skipMigration=1>

Let the student brainstorm some possible instructions that the assistant should understand. Several possibilities are demonstrated in the example video, including the following:

- What time is it?
- What is the date?
- Remember my name
- What is my name?
- Fun fact
- Tell me a joke

How can we make the assistant continue to ask for user input after executing an instruction? Since we don't know how many tasks the user will ask the assistant to do, we should use a **while** loop and then cause the loop to end when some condition is met.

The student may initially opt for implementing a while loop by simply making the loop condition `True`; if that is the case, also help the student see how we can accomplish the same result by using a variable that stores a boolean value.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
