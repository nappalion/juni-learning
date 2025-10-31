### CREATING AND RUNNING A JAVA SCRIPT

Have the student open up AJ1 Project 1: Mad Libs. Show the student the Console and Instructions tab and explain the purpose of each. They should already be familiar with what a console is used for.

Now, have the student create a **Custom Project** (a blank project) to store their reference code for the topics you are about to introduce. To create a Custom Project, have the student click on the Projects dropdown in the My Code navigation, and then scroll down to "Create a new custom project." Name the custom project something descriptive for reference later. In general, whenever you are introducing a new concept in this course, have the student create a Custom Project.

For now, our code will go inside of the templated code (inside `main()`) already provided, but we'll also start creating more files within our projects in this course! Your student should already be familiar with the `main()`method from previous coursework.

In Java, everything must exist inside of a **class**. Notice that a `Main` class was already created for you. Inside of a class we write **methods**, which are what we call functions in Java. Methods perform a specific task. We can give a method information, it can perform its task, and then it can return the result.

The **main method** is where your program begins. Notice that a main method was already created for you, which includes the line `System.out.println("Hello World!")`. This will print "Hello World!" onto the console!

### COMPILATION

Before our code is run, it must be **compiled**. Compiling does two important things:

First, it checks if the code follows the rules of the Java language. If it does not, the compiler will give you an error (and the corresponding line number) to help pinpoint what needs fixing. The compilation process will also be aborted and unfinishable until the error is fixed.

Second, compiling translates your Java source code into a machine language file called an **object file**. We will not need this information for our coding purposes, but it is helpful to know.

### VARIABLES, PRIMITIVE DATA TYPES, AND STRINGS

A **variable** is a way to store information that changes.

One of the things that variables can store are **primitive data types**. Primitive data types are the simplest types of information in Java. Integers, booleans, and doubles are all examples of primitive data types.

Variables can also store references to **objects**. Objects are more complex than primitive data types. One of the objects that we use most often is a String, which is a sequence of characters.

- Show the student how to create a variable that stores an int, boolean, and double.
- Show the difference between **declaring** and **assigning** a variable by doing them on separate lines
- Also discuss the difference between ints and doubles (ints do not have a decimal value while doubles can).
- Then show the student how to create a variable that stores a String

Strings have a bunch of useful methods that perform a particular task. The `charAt()` method returns the character at a particular index in the string. The `length()` method returns the length of the String.

We can also **concatenate** a string by using the `+` symbol between two strings. To concatenate means to combine.

### INPUT AND OUTPUT, AND COMMENTING

We've already learned how to output things to the console in Java. If we want to get input from the user instead, one thing we can do is use a **Scanner**. This involves a few different steps:

- First, import the Scanner class by typing `import java.util.Scanner;` at the top of our program.
- Then create a Scanner called in by typing `Scanner in = new Scanner(System.in);`. This will create a Scanner that uses the input typed into the console as it's source.
- Next, ask the user a question by typing `System.out.print("What is your name? ");`. Notice that if we use `System.out.print()`instead of  `System.out.println()`, the user can type the answer on the same line instead of the next one.
- Finally, get the answer and store it in a String variable: `String answer = in.nextLine();`

**Comments** allow us to ignore certain lines of code. There are two main types of comments in Java: single line comments and block comments.

**Single-line comments** can only cover one line, like the name suggests. They're generally used for writing notes or steps. Create single-line comments by typing `//`.

**Block comments** can cover more than one line. Create block comments by typing `/*` at the beginning of the code you'd like to comment out and `*/` at the end.

Have the student try out both types of comments.

### AJ1 PROJECT 1: MAD LIBS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ1-Mad-Lib?skipMigration=1>

Show the student this example to explain the premise of the project: <https://www.madtakes.com/libs/176.html>.

Discuss how you would tackle this project with the student. Consider bringing up the following steps:

- First, create several String variables to store the user input. Make sure to give them descriptive names, such as "noun1", verb2", etc.
- Then use a Scanner to get user input.
- Finally, concatenate the variables together to print out a story!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ2 PROJECT 2: CHATBOT

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ1-Chatbot?skipMigration=1>

Brainstorm different questions that the chatbot could ask the user.

Ask a question, save the response in a variable, and then respond to the answer.

Repeat this process until the student has implemented at least 3 questions!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
