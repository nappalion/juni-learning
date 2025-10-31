### VARIABLES AND STRINGS

Do you know what a variable is? A variable is used to store something that changes - it can store any type of data, like a number or some words (i.e. a string).

When you're defining a variable in Python, if it's a string, it has to go in quotes.

Try using a variable `x` to store the string `Hello world` and printing that string.

How do we get the number of letters in a string? Show the student how to use the `len()` function.

Now, try printing `x` and the length of the string stored in `x`.

### ASKING THE USER FOR INPUT

To ask the user for input, use `input('Please enter your name')`.

This will make the computer ask the user for input. However, we need to make sure we store the result of the input somewhere. Have the student store the response in a variable.

Now, try asking the user for their name and age.

### STRING CONCATENATION

What if you want to print something with strings and variables in it? This is called **string concatenation**. Combine the strings and the variables with a `+` sign, like this: `print('Your name is' + name + 'and you are' + age + 'years old.')`.

Have the student ask the user for a random word and then print out `The first letter of __ is __.` You will need to discuss how to get the `ith`letter in a string with `word[i]`.

Have the student ask the user for a random word and then print out `Your random word is __ and it has __ letters.`. You will need to discuss the `str()` function to cast integers into strings.

Have the student ask the user for two random numbers, one at a time, and then print out `The sum of your numbers is __.` You will need to discuss the `int()` function to cast strings into integers (note that all inputs to `input()` are read in as strings).

### COMMENTS

When we write code, it's important to leave comments in the code to describe what we're doing. This makes the code more readable in case you or another person needs to come back and edit it later.

In Python, any line that starts with `#` is a comment.

You can also use `#` to comment out some code you want to temporarily prevent from running.

Have the student add a comment to describe the user input they are collecting.

### PS1 PROJECT 1: MAD LIBS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS1-Mad-Libs?skipMigration=1>

Do you know what a mad lib is? Show the student this example of a mad lib: <http://www.madtakes.com/libs/176.html>.

Create your own mad lib by asking the user for any number of nouns, adjectives, verbs, or other types of words. Ask for at least five words. Then, print the mad lib with these words filled in!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS1 PROJECT 2: INDEX PICKER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS1-Index-Picker?skipMigration=1>

Ask the user to enter a word, and then an index (i.e. a number). Then, print out the word the user entered and the letter at the index the user entered.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS1 SUPPLEMENTAL PROJECT 1: SPACE MOUNTAIN

SOLUTION LINK :<https://repl.it/@JuniLearning/PS1-Space-Mountain?skipMigration=1>

The engineers at Space Mountain need to make sure their roller coaster is safe. Because the roller coaster has such precise physics, it will only be safe if the total weight of the four passengers in each car does not exceed 900 pounds. Write a program that allows the user to enter each rider's weight, and print how much weight capacity remains after each rider.

MEDIUM

### PS1 SUPPLEMENTAL PROJECT 2: TIP CALCULATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/PS1-Tip-Calculator?skipMigration=1>

Help the user calculate their tip at a restaurant. Ask the user for their total bill amount and what percent they would like to tip. Then, calculate the tip. Print out the tip rounded down to the nearest dollar, then rounded down to the nearest cent.

Note: To convert a string into a decimal value, use the function `float()`. To print out a float (decimal) rounded to two decimal points, use `str("%.2f" % num)`, where `num` is the variable that stores the float.

WARMUP

### PS1 SUPPLEMENTAL PROJECT 3: RELAY RACE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS1-Relay-Race?skipMigration=1>

A team just ran a 4x400 relay race, in which each of 4 runners ran one 400m lap around the track, and they recorded their individual times. They want to know their total time as a team, as well as their average time for one lap. Write a program that prompts each member of the team for their time (in seconds), and then prints out both the total time and the average time for each lap.

Note: To convert a string into a decimal value, use the function `float()`.
