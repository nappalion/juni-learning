### PRIMITIVE TYPES

SOLUTION LINK :<https://repl.it/@JuniLearning/JS1-Primitives>

**Primitive types** in Java are built-in data types that can be stored inside variables. The four primitive types we will discuss today are `int`, `double`, `char`, and `boolean`.

An **int** is an integer. Have the student initialize an `int` variable with `int x = 5;`. Notice that every time we create a new variable in Java, we have to start with its type, but we don't have to state the type when we use the variable again. Then, have the student print out the value of the variable: `System.out.println(x);`.

A **double** is a decimal number. Have the student initialize a `double` with `double y = 3.0;`. Then, have the student print out the value of the variable: `System.out.println(y);`. Notice that every line of code in Java must end in a semicolon!

A **char** is a character, like a letter, number, or punctuation. Have the student initialize a `char` with `char z = 'a';`. Then, have the student print out the value of the variable: `System.out.println(z);`. Note that in Java, `chars` are wrapped in single quotes.

A **boolean** stores either `true` or `false`. Have the student initialize a `boolean` with `boolean isCold = false;`. Then, have the student print out the value of the variable: `System.out.println(isCold);`.

### STRINGS

**Strings** are sequences of characters, or words. Unlike the variable types we have just learned about, Strings are not primitive variables in Java. They are called **objects**. We will learn more about objects later, but for now just know that objects usually have more functionality than primitives, and we have to capitalize the class they belong to (like `String`).

Have the student initialize a `String` variable with `String word = "hello";`. Then, have the student print out the string: `System.out.println(word);`.

Strings have built-in methods - for now, think of these as operations you can perform on strings. Have the student try printing out `word.length()` and `word.charAt(0)` and figuring out what these methods do.

**String concatenation** is when we want to combine a string with another variable by using the `+` symbol between strings and variables. For example, `String name = "Bob"; System.out.println("My name is " + name);`. Have the student try writing the code that will output `[word] has [num] characters.`and `The first letter of [word] is [letter].`.

A **substring** is a contiguous sequences of characters inside of a string. Show the student `word.substring(startIndex, endIndex)`. Make sure they understand that the end index is non-inclusive, so we only get the the substring that starts at the start index and ends at one position before the end index.

### INPUT/OUTPUT

We've already learned how to print things out in Java, but what if we want to get input from the user? There are four steps:

First, we import the `Scanner` class to help us, by adding `import java.util.Scanner;` to the top of our program.

Then, we create our `Scanner` variable. Inside our main code, we can create a variable called `in` with `Scanner in = new Scanner(System.in);`. This means our `Scanner` is going to be using the input typed into the console.

Next, we ask our user the question we want to answer by using `System.out.print("What is your name? ");`. Notice that if we use `System.out.print()` instead of `println()`, and we add a space to the end of our question string, we can type in the answer right next to the question.

Finally, we get the answer by creating a string and storing it: `String answer = in.nextLine();`.

### JS1 PROJECT 1: CHATBOT

SOLUTION LINK :<https://repl.it/@JuniLearning/JS1-Chatbot?skipMigration=1>

Let's create a chatbot we can talk to! We are going to program the computer to ask different questions and respond appropriately to the user's response.

For example, the chatbot can start by asking, "What is your name?" and respond by saying, "Nice to meet you, [name]!"

The chatbot can also ask, "What is your favorite food?" and respond by saying, "Aw man, I'm allergic to [food]!

Program your chatbot to ask and respond to at least five questions.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS1 PROJECT 2: FIRST MIDDLE LAST

SOLUTION LINK :<https://repl.it/@JuniLearning/JS1-First-Middle-Last?skipMigration=1>

Ask the user for a word and then print out the first, middle, and last characters!

**Instructor Note:** This project focuses on the `charAt()` method. If you'd also like to practice with substrings, a great extension would be to print out three different strings that modify the original word: one with the first letter removed, one with the middle letter removed, and one with the last letter removed!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS1 SUPPLEMENTAL PROJECT 1: MAD LIBS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS1-Mad-Libs?skipMigration=1>

Let's play Mad Libs! Ask the user to input different parts of speech, like nouns, verbs, adjectives, or numbers. Then print out the story, filling in the blanks with the words the user inputted. Feel free to use an online template for your Mad Lib (like the one [here](https://i.pinimg.com/474x/93/90/4b/93904bb25db9198d8ed5627d839449c1--good-ideas-cute-ideas.jpg)) or write your own!

MEDIUM

### JS1 SUPPLEMENTAL PROJECT 2: DIVISION FACTS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS1-Division-Facts?skipMigration=1>

A math teacher needs your help! He needs you to write a program that, given two inputted numbers, can calculate the quotient as well as the remainder. He wants you to print out, "** divided by ** equals ** with a remainder of **." Note: You are not allowed to use the `%`operator!
