### INTRODUCTION TO RECURSION

**Recursion** is a programming technique that applies to problems whose solutions are deeply tied to subproblems. A recursive function is a function that calls itself in the function body.

When we think about how to use recursion to solve a problem, we have to figure out what the base cases are and what the recursive block is.

- The **base case** is the simplest possible case for the problem, when we know the answer without doing any calculation. (There may be more than one, depending on the situation!)
- The **recursive block** is how we call our function again on a simpler version of the problem. We keep doing this until the base case is reached.

One real world situation that could be defined recursively is the process of painting a set of Russian nesting dolls. Once you paint a doll, the paint is wet so you can't open it! To be efficient with our time, we would probably want to paint the inner dolls before painting the outer ones.

We can think of this process recursively. Can the current doll open? If yes, open it and paint what's on the inside. If it can't open, paint it and then put it inside the previous doll. Keep doing this until we have closed the largest doll and then painted it.

### AM4 PROJECT 1: RECURSIVE FACTORIALS

SOLUTION LINK :<https://repl.it/@JuniLearning/AM4-Recursive-Factorials?skipMigration=1>

Write a recursive function that takes in a number and returns the factorial of the number.

In math, the factorial of a number n is written n! and is defined to be `n * (n - 1) * (n - 2) * ... * 3 * 2 * 1`. For example, if `n = 5`, then `n! = 5 * 4 * 3 * 2 * 1`.

What is the base case? It's the smallest input that makes sense in the context of the problem; the smallest number that makes sense to use in our factorial function would be 1, so that's our base case.

How do we modify the input when we make the recursive call? We should subtract 1 from the input, so that we get closer to our base case.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM4 PROJECT 2: RECURSIVE EXPONENTS

SOLUTION LINK :<https://repl.it/@JuniLearning/AM4-Recursive-Exponents?skipMigration=1>

Write a recursive function that takes in two numbers, called b (for base) and p (for power), and returns the value of b to the power of p.

You may need to elaborate what it means to raise something to the power of another number. When we say b to the power of p, we mean that we should multiply p b's together. For example, 3 to the power of 4 would be `3 * 3 * 3 * 3`.

What would the base case be? We want our function to work for positive values of p, so again our base case would be that p is equal to 1. If that's the case, what should be returned?

How should we modify the input when we make the recursive call? Since our base case is `p = 1`, we should make p get smaller so that we get closer to the base case.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM4 PROJECT 3: RECURSIVE FIBONACCI NUMBERS

SOLUTION LINK :<https://repl.it/@JuniLearning/AM4-Fibonacci-Numbers?skipMigration=1>

Write a recursive function that takes in a number n and returns the nth Fibonacci number.

The Fibonacci sequence is a special ordering of numbers that starts with 0 and 1, and then every next term is the sum of the two previous terms.

For example, starting with 0 and 1, the next term would be `0 + 1 = 1`; the following term would be `1 + 1 = 2`, and then `1 + 2 = 3`, then `2 + 3 = 5`, and so on. The first 8 terms of the Fibonacci sequence is 0, 1, 1, 2, 3, 5, 8, and 13.

When you're thinking about the base case, keep in mind that there may be more than one! (In this situation, remember that the sequence starts out with two terms, namely 0 and 1.)

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM4 SUPPLEMENTAL PROJECT 1: BINARY CONVERTER

SOLUTION LINK :<https://repl.it/@JuniLearning/AM4-Binary-Converter?skipMigration=1>

Write a function that takes in a number and returns the equivalent of that number in binary. We will do this both iteratively and recursively.

The numbers we are very used to using are base 10 numbers; one thing that this means is that we have 10 different digits (0 through 9) that we can use to write numbers. Binary is just another way to represent numbers, but where there are only 2 different digits that we can use, namely 0 and 1. Can you list out the first 10 numbers that are only made up of 0's and 1's? (0, 1, 10, 11, ...)

In base 10, each of the digits represents an amount of a different power of ten. That's why we have the 1's spot (10^0^), the 10's spot (10^1^), the 100's spot (10^2^), and so on; 10 is the base of each of those numbers. For example, the number 405 can be expanded as 4 _ 10^2^ + 0 _ 10^1^ + 5 _ 10^0^. The spots in base 2 use a 2 in the base of those numbers, rather than a 10. That means that the spots in a binary number are the 1's spot (2^0^), the 2's spot (2^1^), the 4's spot (2^2^), the 8's spot (2^3^), and so on. For example, the number 11 in binary is 1011, since 1 _ 2^3^ + 0 _ 2^2^ + 1 _ 2^1^ + 1 \* 2^0^ = 8 + 0 + 2 + 1 = 11.

Show the student that 10 is 1010 and that 5 is 101. Help them realize that both 10 and 11 are building off of 5, if you consider the binary number as a string. 10 and 11 build off of 5 because they are both 5 when we compute int(10/2) or int(11/2). Thus, the extra digit is a 0 if the current number can be evenly divisible by 2, and 1 if it cannot.

Walk them through the process of converting a number like 12 to binary. 12 % 2 = 0, so 0 is our first digit. 12 // 2 = 6, so that's the next number that we use. 6 % 2 = 0, so the next digit is 0, and so on. The tricky part is just recognizing that new digits need to be added to the front of our output string, not the end of it.

Converting a number to binary makes more sense when done recursively, since we are constantly performing the same action on a smaller piece of the original input. Walk the student through creating it recursively.
