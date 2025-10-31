### RECURSION

**Recursion** is when a method calls itself. It's also a technique that's used to solve problems that can be divided into **subproblems**: smaller problems of the same type.

A recursive method repeatedly splits a problem into subproblems until the subproblems can't be split anymore. Then the computer goes back up the chain of recursion, combining all the pieces of the problem to find the solution.

Every recursive method has a base case and a recursive case:

The **base case** is the simplest version of the problem. We always know the answer to the base case, so we can return it immediately! The base case is the turning point in our recursion where we start going back up the chain of recursion. Instead of further dividing the problem, we start putting the pieces back together. We use the base case to find the answer to bigger subproblems, which in turn helps us find the answers to even bigger subproblems, and so on!

The **recursive case** is composed of all the cases other than the base case. It's where we have to keep dividing the problem into subproblems and calling the method to solve them. The recursive case should always get us closer to the base case, and it should logically construct the correct answer.

### SUM OF THE FIRST N NUMBERS

**Reference Code:** <https://repl.it/@JuniLearning/Sum-of-the-First-N>

**Instructor Note:** Recursion is best understood in context. Walk through the given reference code until the student can explain what's happening in their own words.

Say we want to find the sum of the first n numbers. For example, the sum of the first 5 numbers is 5 + 4 + 3 + 2 + 1 = 15.

We can solve this problem iteratively or recursively. To solve the problem **iteratively** means to do it the regular way, using a for-loop to repeat certain lines of code.

Now let's look at the **recursive** solution. Remember, recursion works by breaking down a problem into smaller sub-problems, and then combining all the answers at the end.

The base case will be when `n <= 1`, because the sum will just be 0 or 1!

- Show that if we call the method with the arguments 0 or 1, the method can return the answer immediately without ever reaching the recursive case.

The recursive case consists of `n + sumOfTheFirst(n-1)`.

- Emphasize that the recursive case handles everything the base case doesn't (ex. 2,3,4,5,6 etc.)
- Emphasize that when the method calls itself we get closer to the base case.
- Explain how the recursive case logically constructs the correct answer

**Tracing** a method means printing each step to see what happens.

- Trace the method by adding `System.out.println(n))` at the top of the method, and right before both return statements. That way the student can see when we enter and return from each method.
- If the student is still struggling to conceptualize what's happening, consider drawing out the recursive chain. Show how we go down the chain of recursion, hit the base case, and then come back up.

What would happen if we removed the base case?

- Test their hypothesis and discuss the results. Emphasize that the base case is the turning point when we go back up the chain of recursion!

What would happen if the recursive case didn't get us closer to the base case (ex. `sumOfTheFirst(n+1)` or `sumOfTheFirst(n)`)?

- Test their hypothesis and discuss the results. Emphasize that the recursive case must get us closer to the base case, and logically construct the correct answer.

### CALL STACK

The **call stack** is what your computer uses to keep track of recursive calls. As we perform more recursive calls, we put another method on the top of the call stack. Once we hit the base case, we remove the top value from the call stack, returning the value to the next method, and so on and so forth.

**Stack overflow** is when we try to execute too many recursive methods, and we run out of space on the stack. This typically happens when we don't have a base case, or the recursive call doesn't get us closer to the base case.

**Recursive overhead** is the extra amount of time and memory that's required to add another method to the call stack. Because of the overhead, iterative solutions are generally a little faster than recursive ones. However, if a problem is easier to solve using recursion, it's usually worth the minor loss in and speed to do it that way.

### AJ4 PROJECT 1 RECURSION PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ4-Recursion-Practice?skipMigration=1>

1\. Write a recursive method that takes in a base and a power and returns the value of the exponent.

2\. Write a recursive method that takes in a number and returns the factorial of the number.

3\. Write a recursive method that takes in a number and returns the sum of the digits in that number.

- **Instructor Note:** First ask the student to write a method that returns the value of the ones digit (hint: you need to use mod). Then, figure out how to write a method to get the value of the tens digit.

4\. Write a recursive method that takes in a number n and returns the nth Fibonacci number. Remember, the Fibonacci sequence is 0, 1, 1, 2, 3, 5, 8...

5\. Write a recursive method that takes in a word and returns True if the word is a palindrome, and otherwise returns False.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ4 PROJECT 2 DIVISIBLE BY 7

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ4-Divisible-by-7?skipMigration=1>

**Instructor Note:** This problem is substantially more difficult than the others. However, it is meant to help the student adapt to harder, algorithmic problems.

Make sure to thoroughly explain the theorem until they understand it. Run through multiple examples until they see the recursive pattern. (Ex. if `n = 1234` then `num1 = 123` , `num2 = 4`., and `result = 123-(4*2) = 115`. To determine if 115 is divisible by 7, repeat the same process.)

First brainstorm what the base case should be. Then determine the steps for the recursive case.

There are multiple ways to divide n into the two numbers: One method is to convert n into a String, split the String into two substrings, and then parse the two Strings back into ints. Another method is to divide n by 10 and cast it to an int to get the left digits. Then calculate n % 10 to get the right-most digit.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
