### CHECK-IN #2: TIME COMPLEXITY

**Time-1**: What is Big-O analysis? **Sample answer**: "A way for us to compare the speed and efficiency of different algorithms."

**Time-2**: Find the Big-O of each of these functions:

- `f(n) = n^2+1000n`
- `f(n) = log(n) + sqrt(n)`

- **Hint**: which of these functions grows faster?

- `f(n) = 1*2*3*4*...*n`

**Time-3**: Look at the definition of `weirdFunction`. What is the best case scenario? What is the worst case scenario? What is the Big-O of `weirdFunction`?

**Time-4**: What is the time complexity of `function1`? Let `n` be the length of `nums`.

**Time-5**: What is the time complexity of `function2`?

### CHECK-IN #2: LINEAR SEARCH

**Linear-1**: What is Linear Search? When can we use it? Can you describe how it works by drawing out an example?

**Linear-2**: The `linearSearch()` function takes in a list and searches for a particular number, but it's incomplete. Fill in the missing code to create a working Linear Search function. Be sure to test the function after adding your code!

**Linear-3**: What is the time complexity of Linear Search? Can you describe the best and worst case scenarios?

### CHECK-IN #2: BINARY SEARCH

**Binary-1**: What is Binary Search? When can we use it? What are the two ways we can implement it? Can you describe how it works by drawing out an example?

**Binary-2**: The `binarySearch()` function takes in a list and searches for a specific number within the list, but it's incomplete. Fill in the missing code to create two working Binary Search functions, one that works iteratively and one that works recursively. Be sure to test the function after adding your code!

**Binary-3**: What is the time complexity of Binary Search? Can you describe the best and worst case scenarios?

### CHECK-IN #2: SELECTION SORT

**Selection-1**: What is Selection Sort? Can you describe how it works by drawing out an example?

**Selection-1**: Given `list1 = [2, 5, 10, 3, 6, 1]`, what will `list1`look like after 2 passes of Selection Sort?

**Selection-2**: The `selectionSort()` function takes in a list and sorts the numbers from largest to smallest, but it's incomplete. Fill in the missing code to create a working Selection Sort function. Be sure to test the function after adding your code!

**Selection-3**: What is the time complexity of Selection Sort? Can you describe the best and worst case scenarios?

### CHECK-IN #2: INSERTION SORT

**Insertion-1**: What is Insertion Sort? Can you describe how it works by drawing out an example?

**Insertion-1**: Given `list2 = [3, 7, 2, 5, 10, 1]`, what will `list2`look like after 3 passes of Insertion Sort?

**Insertion-2**: Finish the incomplete `insertionSort()` function. Be sure to test the function after adding your code!

**Insertion-3**: What is the time complexity of Insertion Sort? Can you describe the best and worst case scenarios?

### CHECK-IN #2: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM-Check-In-2-Additional-Project?skipMigration=1>

Copy in the code for each of the sorting functions that you have previously written, and write some tests to determine how fast each algorithm runs in a given scenario.

Some possible scenarios to consider testing would be when the list to be sorted is already completely random, when it is already sorted, when it is sorted and reversed, and how many elements are in each of these lists (eg. n = 100, n = 1000, n = 2000, etc.).

Remind the student to import the time module and that they can use `time.time()` to get the current time as a floating point number.

You may need to show the student how to use `copy.deepcopy` to make a copies of the random list (we need to use `copy.deepcopy` to get a deep copy rather than a shallow copy in Python). Alternatively, you could just generate a completely new list for each test.

You may also need to show the student how to use `list.sort(reverse=True)` to sort a list from largest to smallest.
