### SUBSTRINGS

Suppose we wanted to extract a part of a string to store in a variable, rather than the entire string; how would we do so? For example, let's say the user gives the input "09/19/1999" when prompted for their birthday, and you would like to store the month, day and year in separate variables.

We can do this by taking a **substring**, or smaller part, of the string. This is similar to extracting individual characters from a string using `x[index]`, but now we must indicate a starting index and an ending index: `x[startIndex:endIndex]`.

- Note: the `endIndex` is **exclusive**, meaning that the character located at this index is not a part of the new substring.

Have the student extract the day, month and year from the above example using this method.

Stress to the student that this method **does not** modify the original string, but instead creates a new one.

Here are some common substring shortcuts, assuming s is some string

- `s[:i]` creates a substring from the beginning of `s`, up to (but not including) the character at index `i`.
- `s[i:]` creates a substring from the character at index `i`, all the way to the end of the string.
- `s[:-1]` creates a substring from the beginning of `s`, up to (but not including) the very last character in `s`. Similarly, we can use `s[:-2]` to grab everything but the last 2 characters, `s[:-3]` to grab everything but the last 3, etc.

The above problem can also be solved using the `string.split("delimiter")` function, where the delimiter is the character you would like to split the string by.

- Note: the resulting output from `split()` is a list, rather than a substring.

### AM5 PROJECT 1: RECURSIVE CASCADE

SOLUTION LINK :<https://repl.it/@JuniLearning/AM5-Recursive-Cascade?skipMigration=1>

Write a cascade function: cascade() takes in a string, and then prints the first char on a line, then the first 2 chars on the next line, then the first 3 chars on the next line, and so on, until the full string is printed. (It will look like a staircase in the end!)

For example, `cascade("dog")` would result in:

- d
- do
- dog

Now, write an inverse cascade function, which first prints "dog", then "do", then "d".

**Instructor note**: this may be a good opportunity to introduce the concept of **head recursion**, where the recursive call happens somewhere in the beginning of the function body, as well as **tail recursion**, where the recursive call happens somewhere at the end of the function body.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM5 PROJECT 2: RECURSIVE PALINDROME CHECKER

SOLUTION LINK :<https://repl.it/@JuniLearning/AM5-Recursive-Palindrome-Checker?skipMigration=1>

Write a recursive function that takes in a string and returns `True` if the string is a palindrome, and otherwise returns `False`.

If necessary, discuss with the student that a palindrome is a word that reads the same when spelled forwards or backwards. For example, the word "racecar" is a palindrome, since it's the same word forwards or backwards.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### STACKS

In Python, a **stack** is essentially just a new way to think about using lists. When have you seen or used a *stack* of something in real life? Should think of a stack of papers, plates, etc.

**Last In, First Out (LIFO)**: In a stack, you can only access one element at a time - the element that you most recently added to the stack. This means that the only things that we can do with a stack is put something on it, see what's on top, and take off the top thing.

Stacks can oftentimes be used to solve recursive problems. Recursive problems require us to compute something, do some calculations with the smaller input, and then come back to our previous computation. Stacks provide a concise way of doing this. Additionally, Python will sometimes throw an error if we go too deep with our recursion, so with recursive functions sometimes we have to limit the input size; when we use a stack, we can "recurse" much deeper.

Adding something to a stack is easy; we just use append, like we're already accustomed to doing. The "top" thing in a stack is really just the last thing in a list; to see the last thing in a list, we can just use the index of -1 (ex: `myStack[-1]`).

To remove the top-most element of the stack, you can use `stack.pop()`. Show your student what happens when you use `pop()` on a stack (it removes the last element, and returns it).

### AM5 PROJECT 3: PARENTHESES VALIDATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/AM5-Parentheses-Validator?skipMigration=1>

Write a function that takes in a string made up of the characters `( ) { } [ ]`, and returns whether or not it could be part of a valid expression or not. Give an example of a valid expression: `([]{})` and an example of an invalid expression: `{([]})`. Why is the second expression invalid? It is invalid because a set of brackets closes (namely, the curly brace "}") before a set of brackets that opened inside of them closes (namely, the parenthesis ")").

First, solve the problem iteratively. Have the student brainstorm potential algorithms for the problem. What needs to happen before every closing bracket? (The matching opening bracket would need to come before it in the string.)

Do you think a stack will help you solve the problem? Why or why not? What else do you need? Guide the student to create a dictionary of associated open and close brackets. Now, iterate through the brackets and append/pop from the stack accordingly.

You can also solve this problem recursively. What would be the base case? What would be the simpler version of the problem to send in the recursive call?

How is the stack in the iterative version effectively checking if a set of parentheses is valid? Can that information be used recursively?

Guide the student to create a recursive function that finds an instance of `()`, `[]`, or `{}`, and recursively calls the string with the complete pair deleted. (We can concatenate substrings.)

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM5 SUPPLEMENTAL PROJECT 1: RECURSIVE SUM AND MAX

SOLUTION LINK :<https://repl.it/@JuniLearning/AM5-Recursive-Sum-and-Max?skipMigration=1>

Just how we get a substring of a string, we can get a "sublist" of a list. The syntax is exactly the same: the difference is that indices that we use refer to elements, not to individual characters.

Make a recursive function that sums the elements of a list. We can do this by always returning the first element plus the result of calling the function on the remaining portion of the list.

Make a recursive function that finds the maximum of a list. We can do this by looking at the numbers on the ends of the list, and returning the result of calling the function on the list with the smaller element ignored.

CHALLENGING

### AM5 SUPPLEMENTAL PROJECT 2: SUBSTRING GENERATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/AM5-Substring-Generator?skipMigration=1>

Create a function that takes in a string and returns a list of all possible substrings of the original string.

Walk the student through the algorithm first. For each letter in the string, it can either be included in a potential substring or not. Draw out the tree for a simple string like 'abc'. There should be two branches for each tree, meaning that there are two recursive calls.

An issue that will arise is creating duplicate substrings in the list. A simple way of getting rid of duplicates is to make the list into a **set** and then back into a list again. Demonstrate how to create a set from an existing list by using `set(*myList*)`.
