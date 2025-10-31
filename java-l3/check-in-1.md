### CHECK-IN #1: RECURSION

**Recursion-1:** What is a recursive method? What are the two key components of any recursive method?

**Recursion-2:** What would happen if you had no base case? What would happen if the recursive call didn't get you closer to the base case?

**Recursion-3:** Write a recursive method that returns the length of a string without using the `string.length()` method.

**Recursion-4:** Pascal's triangle is a group of numbers arranged in the shape of a triangle. The value of each number is determined by summing the two numbers directly above it (or 0 if there is no number). Additionally, the top of the triangle begins with 1. Pascal's triangle is usually arranged to look like a equilateral triangle, but we can also arrange it so that it fits in a grid like this:

             Column
        0  1  2  3  4  5

Row 0: 1
Row 1: 1 1
Row 2: 1 2 1
Row 3: 1 3 3 1
Row 4: 1 4 6 4 1
Row 5: 1 5 10 10 5 1

Write a recursive function that finds the number in Pascal's triangle at the given row and column.

**Recursion-4:** Referring to the starter code, what will be printed if we call `strangeMethod(5)`?

### CHECK-IN #1: TIME COMPLEXITY

**Time-1:** What is Big-O analysis?

**Time-2:** Find the Big-O of each of these functions:

- `f(n) = 25n^2 + 20n + 15n^3`
- `f(n) = log(n) + sqrt(n)`
- `f(n) = 1*2*3*4*...*n`

**Time-3:** What is the best and worst case time complexity of `method1`?

**Time-4:** What is the time complexity of `method2`?

**Time-5:** What is the time complexity of `method3`?

### CHECK-IN #1: LINEAR SEARCH

**Linear-1:** What is linear search? When is it useful? Can you describe how it works?

**Linear-2:** The `linearSearch()` method takes in a list and searches for a particular number, but it's incomplete. Fill in the missing code to create a working linear search function. Be sure to test the method after adding your code!

**Linear-3:** What is the time complexity of linear search? Can you describe the best and worst case scenarios?

### CHECK-IN #1: BINARY SEARCH

**Binary-1:** What is binary search? When can we use it? What are the two ways we can implement it? Can you describe how it works?

**Binary-2:** The `binarySearch()` function takes in a list and searches for a specific number within the list, but it's incomplete. Fill in the missing code to create two working binary search methods, one that works iteratively and one that works recursively. Be sure to test the method after adding your code!

**Binary-3:** What is the time complexity of binary search? Can you describe the best and worst case scenarios?

### CHECK-IN #1: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ-Check-In-1-Additional-Practice-Project?skipMigration=1>

Compare the relative speeds of linear and binary search! Generate an array of 100,000 integers and run 100,000 tests for each algorithm. Record when you begin and end testing for each algorithm, and compare the difference in time!

**Hint: **Use `System.currentTimeMillis();` to get a time stamp to the nearest millisecond.
