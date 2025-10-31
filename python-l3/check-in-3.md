### CHECK-IN #3: BUBBLE SORT

**Bubble-1**: What is Bubble Sort? Can you describe how it works by drawing out an example?

**Bubble-1**: Given `list1 = [4, 8, 2, 1, 10, 0]`, what does `list1`look like after 2 passes of Bubble Sort?

**Bubble-2**: Finish the incomplete bubbleSort() function. Be sure to test the function after adding your code!

- **Bonus:** Ask the student how they can increase the efficiency of Bubble Sort. They should suggest changing the range of the for loop for an early cutoff.

**Bubble-3**: What is the time complexity of Bubble Sort? Can you describe the best and worst case scenarios?

### CHECK-IN #3: MERGE SORT

**Merge-1**: What is Merge Sort? Can you describe how it works by drawing out an example?

**Merge-1**: Would it make sense to ask what a list looks like after 2 passes of Merge Sort? What does it use in place of passes?

- **Suggested Answer:** No, because Merge Sort doesn't have passes! Instead it uses recursion.

**Merge-2**: The function `merge()` combines two sorted lists together, and is an important part in implementing Merge Sort in code. Finish the incomplete `merge()` function. Be sure to test the function after adding your code!

**Merge-3**:What is the time complexity of Merge Sort? Can you describe the best and worst case scenarios?

### CHECK-IN #3: QUICKSORT

**Quick-1**: What is Quicksort? Can you describe how it works by drawing out an example?

**Quick-1**: Would it make sense to ask what a list looks like after 2 passes of Quicksort? What does it use in place of passes?

- **Suggested Answer:** No, because Quicksort doesn't have passes! Instead it uses recursion.

**Quick-2**: The function `partition()` takes in a list and pivot, and is an important part of implementing Quicksort in code, but it is incomplete. Finish implementing the function. Be sure to test the function after adding your code!

**Quick-3**: What is the time complexity of Quicksort? Can you describe the best and worst case scenarios?

### CHECK-IN #3: FILE INPUT/OUTPUT

**File-1,2**: Ask the user to input a word. Then, write the word letter by letter (one letter on each line) into an external file.

**File-3,4**: Reading from the file that you just created, create a dictionary where the keys are the unique letters of your input and the values are how often those letters occur.

**File-4**: What is the difference between .read() and .readlines()?

### CHECK-IN #3: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM-Check-in-3-Additional-Project?skipMigration=1>

Each line of the input file contains a single letter. Read in all of the letters in the input file and store them all in a list. Using either Bubble Sort, Merge Sort, or Quicksort, sort the letters from smallest to largest ASCII order and output the results to a file. (Your student may use and modify the code that they previously wrote for any of those sorting algorithms).

The student can use `strip()` in order to get rid of the new line character at the end of each line.

The student can use the `ord()` function to compare the ASCII values of the characters.
