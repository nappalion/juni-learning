### SELECTION SORT INTRODUCTION

The first group of algorithms that we worked with were searching algorithms. Now we will be focusing on a group of algorithms for **sorting**.

Have the student brainstorm ways to sort a list of numbers. If they are having trouble thinking of ways to sort a list, guide them to think intuitively: one intuitive thing would be to find the smallest thing, then the next smallest thing, and so on.

Guide the student towards Selection Sort as a good starting algorithm; it is very straightforward. We loop through the list, find the smallest thing, and put it at the beginning of the list, and take it out of the original list. We continue to do this until we have moved everything from one list to the other.

For some helpful animations, try using <https://visualgo.net/en/sorting>.

### AM8 PROJECT 1: SELECTION SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM8-Selection-Sort?skipMigration=1>

After the student understands the steps of Selection Sort, have them create a function that takes in a list of numbers and returns a list sorted with Selection Sort.

Remember that Selection Sort is simply a process of finding and removing the smallest thing from a list, and repeating that process until the original list is empty.

Note: the in-place approach to selection sort (swapping the minimum with the front of the unsorted portion of the input array) is described in the Big-O Analysis.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### SELECTION SORT BIG-O ANALYSIS

Since we go through the entire list each time, all cases are equally bad. This means every scenario is a worst case scenario!

Suppose our list is of size N; in the first iteration of the outer loop, the inner will run N times; in the second iteration of the outer loop the inner will loop N - 1 times (since the list is one element smaller); this continues until the inner loop runs just once. The total number of iterations of the inner loop is N + (N - 1) + (N - 2) + ... + 1, which the student may recall being equivalent to O(n^2^).

Now that we are dealing with sorting algorithms, we can concern ourselves with another aspect of Big-O analysis; the memory usage. Currently we take a list of n elements, and then we create a new list of n elements; this means our memory (or space) complexity is O(n), because we made an entirely new list with n elements.

How can we save memory? Usually this can be done by editing the list **in-place**, meaning we don't create a new data structure and simply edit the inputted list. Discuss with the student the adjustments that could be made to their existing code to make it more space efficient.

### INSERTION SORT INTRODUCTION

In Selection Sort we looked for the element that would go first in the sorted list, and then looked for the second element, and so on; in Insertion Sort, we determine where the first element in the unsorted list should go, and then the second element from the unsorted list, and so on.

Example: our list is `[5, 3, 4, 2, 1]`. Our result is `[]` (empty).

We first process 5: it's the first thing we've seen, so we'll simply add it to result.

- Unsorted = `[3, 4, 2, 1]` (removed 5)
- Sorted = `[5]`

Now we'll process 3 since that is the first thing in the unsorted list. We initially place 3 at the end of the sorted list, and keep going backwards one element at a time until we find the place 3 belongs. So the sorted list first looks like `[5, 3]`, and then swaps to `[3, 5]` remains like that for this iteration since 3 cannot swap anymore (nothing on its left).

- Unsorted = `[4, 2, 1]`
- Sorted = `[3, 5]`

Now we process 4. These are the swaps that occur in the sorted list:

- `[3, 5, 4]` → 4 is less than 5, so it swaps with 5
- `[3, 4, 5]` → 4 is not less than 3, so no swap

Now we process 2, which swaps all the way until the end.

- Unsorted = `[1]`
- Sorted = `[2, 3, 4, 5]`

Finally we process 1 and output the sorted list.

- Sorted = `[1, 2, 3, 4, 5]`

For some helpful animations, try using <https://visualgo.net/en/sorting>.

### AM8 PROJECT 2: INSERTION SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM8-Insertion-Sort?skipMigration=1>

The steps of Insertion Sort are:

- Remove the first element from the input list
- Place it at the end of the output list
- Swap the number with the previous one until the previous number is less than or equal to the one we inserted
- Repeat until the input list is empty

Have the student write the Insertion Sort algorithm and test it with different examples (an already sorted list, a list in descending order, a list that's completely random, etc.)

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### INSERTION SORT BIG-O ANALYSIS

Brainstorm with the student to determine what the worst case scenario is. The worst case scenario would involve lots of swaps; since we move numbers to the end of the sorted list, there are a lot more swaps to do if the new numbers need to be moved to the front. This means that the worst case scenario is a list in descending order (a sorted array that has been reversed).

In this worst case, in the first iteration of the outer loop we have to do 0 swaps. In the second iteration, we need to do 1 swap; then 2, then 3 and so on until we need to do N - 1 swaps. This is the sum 1 + 2 + 3 + ... + N - 1 which we showed is O(n^2^).

So Insertion Sort is just as slow? Consider the case when our input array is almost all the way sorted (for example, `[1, 2, 4, 3, 5]`). Then Insertion Sort is actually pretty good since it does very little swapping; if we ever find ourselves in a situation where we have a list that is almost sorted, this is a great algorithm for that!

How about the space complexity? Again, we are creating a new output list; discuss with the student what could be done to edit the list in-place. (We could just swap backwards inside of the input list, rather than doing so in a new list.)
