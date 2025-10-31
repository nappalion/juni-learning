### METHODS

A **method** is a block of code that takes in a specific set of inputs, performs a set of operations, and can **return** an output. Commonly these are called functions in other programming languages. Methods let us run specific code repeatedly without having to rewrite the code!

Show the student an example of a method `sum()` which takes in two integers and returns their sum: `public static int sum(int x, int y) { return x+y; }`. Note that for now, we will define our methods inside of the `Main` class, but outside of the `main()` method.

The method **parameters** (in the example, `int x, int y`) are the required inputs for the method. Note that they must be defined with a specified type.

The method declaration must also include the type of the output that is returned (in the example, `int`). If the method does not return anything, then the return type is `void`.

When we use this method in our code, we are **calling** the method. Call the method in our `main()` method. You can use a loop and call the method multiple times to demonstrate how methods give us reusable code.

Have the student practice defining and calling several methods, like `subtract(x,y)`, `double(n)` (double the integer n), and `max(x,y)` (find the maximum of x and y). Feel free to make up more simple methods (there is more methods practice in JS6 Project 2).

### JS6 PROJECT 1: METHODS PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/JS6-Methods-Practice?skipMigration=1>

**Instructor Note**: You can type these problems as comments into a new file for the student to work on.

Write a method that takes in two integers and returns their average. Make sure the average is precise and not rounded!

Write a method that takes in an integer and returns `true` if the number is even and `false` if the number is odd.

Write a method that takes in three distinct doubles and returns the smallest double.

Write a method that takes in an integer and returns its factorial. (You may have to explain factorials.)

Write a method that takes in a base and a power and returns the value of the base raised to that power.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS6 SUPPLEMENTAL GRAPHICS PROJECT: PICASSO

SOLUTION LINK :<https://static.junilearning.com/java1/js6-picasso.java>

We are going to use methods to generate some Picasso-like artwork! Have the student choose three shapes they would like in their artwork.

Write a method to draw the first shape. The shape should have a random color, random location, and random size. Think about which input parameters this method will need and what the method will be returning. You will have to explain to the student how to pass in the `Graphics g` object to the method so that the method can draw the shape. Then, try calling this method 500 times with the appropriate random inputs and see what the artwork looks like!

Repeat this with the second and third shapes. However, instead of drawing 500 of each shape, let's draw 500 total shapes. Every time we want to use one of our methods to draw a shape, let's pick one randomly. What have we learned recently that will help us with this?

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

WARMUP

### JS6 SUPPLEMENTAL PROJECT 1: MIN AND MAX

SOLUTION LINK :<https://repl.it/@JuniLearning/JS6-Min-and-Max?skipMigration=1>

Write a method `max()` that takes in three integers and returns their maximum. Similarly, write a method `min()` that takes in three integers and returns their minimum. Note that you are not allowed to use `Math.min()` or `Math.max()`in your code.

MEDIUM

### JS6 SUPPLEMENTAL PROJECT 2: CAUGHT SPEEDING

SOLUTION LINK :<https://repl.it/@JuniLearning/JS6-Caught-Speeding?skipMigration=1>

You just got pulled over on the highway! Write a method that takes in the speed you were going and a boolean that represents if it is your birthday today. Your method should return "No ticket!" or "Small ticket!" or "Big ticket!" Here are the rules: if you were driving at a speed less than or equal to 65 mph, then you don't get a ticket. If you were driving in between 65 and 80 mph, you get a small ticket. If you were driving at above 80 mph, then you get a big ticket. However, if it is your birthday that day, your ticket level gets dropped by one level. For example, if it's your birthday and you would be getting a big ticket, then you get a small ticket.

MEDIUM

### JS6 SUPPLEMENTAL PROJECT 3: STRING EXPANDER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS6-String-Expander?skipMigration=1>

Write a method that takes in a string and an integer x, and returns a string with each character in the string repeated x times. For example, if you pass in "dog" and 3, then the method should return "dddoooggg."

CHALLENGING

### JS6 SUPPLEMENTAL PROJECT 4: PALINDROME CHECKER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS6-Palindrome-Checker?skipMigration=1>

Write a method called `isPalindrome()` which takes in a string and returns true if the string is a palindrome and false if it not. A palindrome is a word that reads the same backward as forward. Here are some examples:\
`isPalindrome("racecar")` -> true\
`isPalindrome("yes")` -> false\
`isPalindrome("a")` -> true\
`isPalindrome("")` -> true
