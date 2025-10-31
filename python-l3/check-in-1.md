### CHECK-IN #1: STRING FUNCTIONS

**Func-1**: Ask the user for a word. Print out the word with its first and last letters removed.

**Func-2**: Ask the user to enter a sentence with at least two words. Print out the second word in the sentence.

### CHECK-IN #1: RECURSION

**Recursion-1**: What is a recursive function? What are the two key parts of any recursive function?

- **Instructor Note**: The student should be able to explain the base case and the recursive call.

**Recursion-2**: Write a recursive function that takes in a number of rows of a pyramid and returns the number of bowling pins needed to make a pyramid with that number of rows.

- **Instructor Note**: Start by figuring out how many pins are in the 1st, 2nd, 3rd, etc. rows. Then identify the base and recursive cases.

**Recursion-3**: Write a recursive function to calculate the nth Lucas number. The Lucas numbers are very similar to the Fibonacci numbers, because each Lucas number is the sum of the previous two numbers. The only difference is that the Lucas number sequence starts with 2, 1 instead of 0, 1. The first few Lucas numbers are: 2, 1, 3, 4, 7, 11

**Recursion-4**: Referring to the starter code, what will be printed if we call `strangeFunction(4)`?

### CHECK-IN #1: STACKS

**Stacks-1**: What is a stack? How is it different from a list?

**Stacks-2**: Create a stack called `nums` with the numbers 1 through 5 stored in it.

**Stacks-3**: Add a random number to the top of the stack then print the stack out.

**Stacks-4**: Remove the top element of the stack then print the stack out.

**Stacks-5**: Write a function that takes in a string of key presses and returns the word that the key presses produce. A "#" in the string of key presses represents hitting the backspace button. Here are a few examples:

- `makeWord("hi#") -> "h"`
- `makeWord("ok##") -> ""`
- `makeWord("ti#ger") -> "tger"`
- `makeWord("t###") -> ""`

**Instructor Note**: The solution should be stack-based. In addition, with an advanced student, feel free to introduce `"".join()` to convert the stack of characters to a string.

### CHECK-IN #1: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM-Check-in-1-Additional-Project?skipMigration=1>

Write a recursive function that takes in a list of numbers and prints out the first number, then the sum of the first two numbers, then the sum of the first three numbers, and so on up to the sum of all of the numbers in the list.

If your student struggles with this, a modification that you can make is to print each sublist that is being summed up instead of actually calculating the sum. (For example, if your input list is `[1, 2, 3]`, print `[1]` then `[1, 2]`then `[1, 2, 3]`.) Once your student gets this working, they can modify it to print the sum of each sublist.

Feel free to point your student to AM5 Recursive Cascade for help as this project is very similar to that one.

Write another recursive function that takes in a list of numbers. If the list has `n` numbers, your function should print the sum of the first `n` numbers, then print the sum of the first `n-1` numbers, then the sum of the first `n-2` numbers, and so on until it prints just the first number.

Notice that this function prints the same thing as the first function, just in reverse.
