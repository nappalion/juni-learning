### INTRODUCTION TO ALGORITHMS

An **algorithm** is a step-by-step process for completing a certain task. Algorithms are present in our everyday lives; one example is tying your shoelaces. There are several different ways to tie your shoe laces, but each one accomplishes the same task! However, because each method carries its own unique set of processes, it may differ in its efficiency. Which shoelace-tying method results in laces that stay tied for longer? Which method is the fastest? These are the kinds of questions that we ask ourselves when discussing algorithms.

Formally, an algorithm is a method of computation which begins with some input followed by predescripted instructions (i.e., code) that produces some output. Although we have never explicitly said so, we have been using algorithms throughout this course! Recall your factorial and Fibonacci functions.

A common procedure is determining whether an element exists inside of a list or not; this process describes the larger category called search algorithms.

We have checked to see if a list contains an element by using something like `if num in list`; how could we do this a different way? Try brainstorming to come up with a different process.

### LINEAR SEARCH

Let's say we have a list of random numbers, and we're trying to find the number 3 in the list and return its index. How would we go about doing this? We could look through every single item in the list to see if we find the number we're looking for! This is called a Linear Search.

Linear Search is probably the most common way of searching for items in a collection. We've used it several times before when we've used a for-loop to look through the items in a list! Remind the student of max/min functions they may have written.

### AM6 PROJECT 1: LINEAR SEARCH IMPLEMENTATION

SOLUTION LINK :<https://repl.it/@JuniLearning/AM6-Linear-Search?skipMigration=1>

Have the student write a function that takes in a list and a certain value as parameters, and looks for the value in the list. Return `True` if the value is in the list, and `False` if it is not.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### RUNTIME ANALYSIS & BIG-O NOTATION

**Instructor note**: as you work through the problems in this module, consider referencing [this graph](https://www.desmos.com/calculator/jenfkinjmj) on Desmos.

How fast would you say our Linear Search algorithm was? How do you think the speed of the program would change if we were instead searching through a list of 1,000,000 numbers? What if the target number isn't even there? This is what we call the **worst case scenario**, because it means we just looked through every item in our list for no reason!

We can determine how good an algorithm is by estimating its efficiency. We do so by using **Big-O Notation**, which is a way of representing an estimate of the **runtime**: how the time it takes for our algorithm to finish grows as the input grows.

We can describe an algorithm's efficiency by estimating how many operations are performed in relation to the input size; we use "n" to represent the size of the input; n can represent the size of a list, the number of keys in a dictionary, etc.

For example, if we have an algorithm that runs through all n elements of a list twice, and then does 4 other commands, the number of operations would be 2n + 4. When representing things in Big-O Notation, however, we drop everything but the term with the highest degree (exponent), as well as any coefficients (the constant numbers that multiply any term with a variable in it). Knowing this, we can describe the runtime of our algorithm as **O(n)**, also called **linear** runtime.

### AM6 PROJECT 2: BIG-O NOTATION

PROJECT LINK:<https://repl.it/@JuniLearning/AM6-Big-O-Analysis?skipMigration=1>

Explain to the student that the mathematical functions shown represent how many operations some algorithm is performing with input size n, then have the student determine the Big-O notation of that function.

`f(n) = 12n^2^ + n`

- O(n^2^)

`f(n) = n - sqrt(n) + 0`

- O(n)

`f(n) = 11,000,000n + 5`

- O(n)

`f(n) = 1,000,000n - 1,000,000`

- O(n)

`1,234,567 + 6 - 5`

- O(1)
- Note that this is an example of **constant time**, meaning that the runtime has nothing to do with the input at all.

`f(n) = log(n) + 2`

- O(log(n))
- log~base~(n) tells us to what power the base needs to be raised to get us to n. The base doesn't matter when computing the time complexity, but we usually just assume that the base is 2.

`f(n) = n + log(n)`

- O(n)

Challenge: `f(n) = 1 + 2 + 3 + 4 + 5 + 6 + ... + n`

- O(n^2^)
- The exact sum is n(n+1)/2.

Challenge: `f(n, m) = 3log(n) + m^2^`

- O(log(n) + m^2^)

Challenge: `f(n) = 1 + f(n/2); f(1) = 0`

- O(log(n))
- This is a recursive problem: how many times do we need to divide n by 2 to get to 1?

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM6 PROJECT 3: FUNCTION ANALYSIS

PROJECT LINK:<https://repl.it/@JuniLearning/AM6-Function-Analysis?skipMigration=1>

Going through the functions one by one, first encourage the student to try to identify the time complexity independently.

Have the student examine `f1`. The student should realize that quantifying our input is trivial: it's already a number, namely n. Next they should pick an operation to count for figuring out the runtime. They should notice fairly quickly that this function prints exactly n times. Now we need to convert it to Big-O notation to get O(n).

Now examine `f2`: the student should notice we now print n/2 times. They should remember this is still O(n), since we drop constant factors.

The next function `f3` is a bit complicated, so walk through this one with the student. The student should break up the work into figuring out how many times the inner loop will iterate, then how many times the outer loop iterates. They will multiply these numbers to get the total number of prints, and thus the runtime. The inner loop is just like the ones we've been doing earlier: it goes n/4 times. The outer loop is also the same: n/2 times. When we multiply, we'll get n^2^/8, which is O(n^2^) and we're done!

You may need to also walk the student through `f4`. This function follows the same idea as `f3`, except instead of multiplying we'll have to do repeated addition because the number of iterations of the inner loop is dependent upon which iteration the outer loop is on. If we add up the number of iterations that the inner loop has each time it runs, we'll have 1 + 2 + 3 + 4 + ... + n, which we can recall to be O(n^2^).

Have the student go through the rest of the problems by themselves, though they might need help on the list problems, and remind them that we're imagining the **worst possible scenario**.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
