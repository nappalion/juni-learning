### QUICKSORT INTRODUCTION

Module reference code: <https://repl.it/@JuniLearning/AM11-Quicksort>

**Instructor Note**: The helper function for partitioning a function is listed in a separate project for convenience of explanation; the code for Quicksort can be done entirely in a single project.

**Quicksort** is often called **partition sort** because of its use of partitioning, which is another way of dividing up a problem. This makes Quicksort very similar to Merge Sort which, as we saw before, used a Divide and Conquer approach to sorting the list.

We first pick an element in the list to partition on: for simplicity's sake, let's start by choosing the first element in the list (we'll see in our analysis later that this is a naive choice and we will figure out better ones later). This is called the **pivot**.

Then we partition the list into **3 smaller lists**: one is of all the items less than the pivot, one is for everything equal to the pivot, and the third is for things greater than the pivot. These 3 sublists are sorted (using Quicksort) and then combined at the end.

Let's go through an example using the list `[2, 4, 1, 3, 2, 5]`.

- 2 is our pivot since it's the first element in the list.
- To make our sublists, we'll add each element of the original list to one of three (initially empty) lists called Less, Equal, and Greater. When we complete the partitioning phase, we have:
  - Less: `[1]`
  - Equal: `[2, 2]`
  - Greater: `[4, 3, 5]`
- Each of these are then sorted using Quicksort, except for Equal. (Ask your student why -- it's because if all of the elements are equal, it's already sorted).
- In our example, Less only has one element in it, so it's already sorted. Now we will sort Greater: `[4, 3, 5]`.
- Our pivot element is 4 now:
  - Less: `[3]`
  - Equal: `[4]`
  - Greater: `[5]`
- These are all sorted, so we combine them now: combining is simply putting in the order of Less + Equal + Greater. This gives us `[3, 4, 5]`.
- Now we have finished sorting the initial problem's Greater list: going back to the original function call and combining our result lists, we get our result: `[1, 2, 2, 3, 4, 5]`.

### AM11 PROJECT 1: PARTITION

SOLUTION LINK :<https://repl.it/@JuniLearning/AM11-Quicksort?skipMigration=1>

For this particular sorting algorithm, we might benefit from using a helper function. A helper function doesn't really help with performance, it's for the programmer: in this case, it'll help with making our function simpler to implement by making our program modular.

You will likely need to explain how we can return multiple objects and then assign them to different variables simultaneously.

Remember that this partition function will not contain the logic for how we choose the pivot, it is simply given the pivot.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM11 PROJECT 2: QUICKSORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM11-Quicksort?skipMigration=1>

Write a function that takes in a list and sorts it using the Quicksort algorithm.

Here is a high level view of what this function should do.

- Input: the list to be sorted
- Partition the list using the partition function
- Sort each of these partitions (the equal partition need not be sorted: it already is)
- Concatenate the results and output that as the sorted list

Have the student implement the Quicksort algorithm and test it with different inputs.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### QUICKSORT BIG-O ANALYSIS

Since this is a recursive algorithm, we'll use the tree method of finding runtime. Have the student figure out what size the subproblems will be: they should figure out that it depends on how big the partitions are. If there are approximately as many things in the less partition as there are in the greater partition, then the size of the problem is approximately halved.

With cutting the problem in half each time, our Big-O analysis is very similar to that of Merge Sort: linear work per recursive call (the linear work is the partitioning and combining), and the tree is of height log(n) (if we always have the lengths of the less partition and greater partition roughly equal). So in the absolute best case, we have a runtime of O(nlog(n)) which is fast!

Worst case scenario: what if our pivot is so bad that everything lands on one side of it (ex, the greater side)? This means that our problem size isn't halved, but rather only decreased by 1: this is terrible! We still do linear work per level (through partitioning and combining), but the height of our tree is n instead of log(n).

With a height of n and n items in each level, multiplying these two gives a worst case of O(n^2^) which is terrible! Have the student figure out an example of the worst case (it is a list that is almost sorted).

There are a few ways of combating this: an easy one is to pick a better pivot. One idea is to pick a completely random pivot so that, on average, we're close to the median value (which is the ideal pivot).

Another idea is to shuffle the list before sorting it; Shuffling here means the same thing as shuffling a deck of cards: move things around so that if the input happened to be in almost sorted order it will most likely not be in that order now.

Implement one or both of these improvements with your student. There are a variety of ways to shuffle a list; two such ways are given in the reference code.

### AM11 PROJECT 3: SORTING COMPARISON

SOLUTION LINK :<https://repl.it/@JuniLearning/AM11-Sorting-Comparison?skipMigration=1>

Copy in the code for each of the sorting functions that you have previously written, and write some tests to determine how fast each algorithm runs in a given scenario.

Some possible scenarios to consider testing would be when the list to be sorted is already completely random, when it is already sorted, and when it is sorted and reversed. Can you think of any others?

The student's solution does not need to print out test results in the exact same way, or even test all five of the sorting algorithms.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
