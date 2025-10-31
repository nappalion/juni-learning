### LINEAR SEARCH

An **algorithm** is a set of step by step instructions to complete a specific task. At this point we're going to start learning about searching and sorting algorithms! We'll begin with searching algorithms first.

Let's say we have a list of random numbers, and we're trying to find the number 3 in the list and return its index. How would we go about doing this?

We could look through every single item in the list to see if we find the number we're looking for! This is called **linear search**. Here are the steps to complete linear search:

1.  Start at the beginning of the array.
2.  One by one, check each item to see if it's the one you're looking for.

Linear Search is the simplest way to search for items in a collection. You've likely already used this algorithm before!

- Brainstorm some times in which the student has used linear search previously. Remind them of when they've created methods to return the min or the max.

### AJ5 PROJECT 1: LINEAR SEARCH IMPLEMENTATION

SOLUTION LINK :<https://repl.it/@JuniLearning/Linear-Search?skipMigration=1>

Have the student write a method that takes in an array and a certain value as parameters, and looks for the value in the array. Have the function return the index if the item is found and -1 if it is not.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### INTRODUCTION TO BIG-O ANALYSIS

**Instructor Note:** As you work through the problems in this module, consider referencing this graph on Desmos: <https://www.desmos.com/calculator/jenfkinjmj>

How fast would you say our linear search code was? How do you think the speed of the program would change if we were instead searching through a list of 1,000,000?

What if the number isn't even there? If this were true, we would call it the **worst case scenario**, because it means we just looked through every item in our list for no reason! We often look at the worst case scenario when comparing algorithms.

We can categorize an algorithm's efficiency by using **Big-O notation**, which is a way of representing an estimate of the **runtime**: the time it takes our program to run based on the size of the input.

We can describe an algorithm's efficiency by estimating how many operations are performed in relation to the input size; we use "n" to represent the size of the input; n can represent the size of a list, the number of keys in a dictionary, etc.

For example, if we have an algorithm that runs through all n elements of a list twice, and then does 4 other commands, the number of operations would be 2n + 4. When representing things in Big-O Notation, however, we drop everything but the term with the highest degree (exponent), as well as any coefficients (the constant numbers that multiply any term with a variable in it). Knowing this, we can describe the runtime of our algorithm as **O(n)**, also called **linear runtime**.

### AJ5 PROJECT 2: BIG-O PRACTICE

PROJECT LINK:<https://repl.it/@JuniLearning/BigO-Practice-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/BigO-Practice?skipMigration=1>

Explain to the student that the mathematical functions shown represent how many operations some algorithm is performing with input size n. Then have the student determine the Big-O notation of that function.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
