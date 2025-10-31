### MERGE SORT INTRODUCTION

Module reference code: <https://repl.it/@JuniLearning/AM10-Merge-Sort>

**Instructor Note**: The list splitting part and the merging part of Merge Sort have been separated into different projects. You are welcome to skip directly to implementing the integrated version of Merge Sort as shown in the reference code, or you can work through the merge and split functions separately.

We saw that we can sort in O(n^2^) time, but we want to do better than that since that's pretty slow once we have larger inputs.

We'll be using a recursive problem solving technique called **Divide and Conquer**, which requires the problem to be reduced to some smaller version of the problem (i.e. sorting with less items) and a way of combining the answers to those subproblems to construct the answer to the original problem. When have we done something like this before? (Binary Search)

The idea behind Merge Sort is that we will cut a list into two halves, and then sort each half. We do this because it's much faster to "merge" two sorted lists together than it is to put two unsorted lists together.

Show the student the tree of recursive calls: the root is the initial unsorted list, and it has two branches which are the two unsorted halves: this continues until the lists reach length 1. We can walk through the entire algorithm here: <https://www.hackerearth.com/practice/algorithms/sorting/merge-sort/visualize>

Before we worry about splitting a list and sorting each individual part, let's just focus on creating a function that can "merge" two sorted lists together.

### AM10 PROJECT 1: MERGE

SOLUTION LINK :<https://repl.it/@JuniLearning/AM10-Merge-Sort?skipMigration=1>

**Instructor Note**: The function that this project refers to is the `merge`function found in the reference code.

How can we efficiently put these two lists together? The student might suggest adding one list behind the other: this is a very common mistake but is on the right track.

A hint is to construct the larger sorted list one element at a time. Ask them if they had to figure out the first element of the sorted list, which one would it be? This should get them thinking about comparing the first items of the sublists which is great!

Once they figure it out, they might have a bit of trouble with the end part when one list runs out of items to output but the other still has some: walk through some examples with them and it should become clearer.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM10 PROJECT 2: SPLIT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM10-Merge-Sort?skipMigration=1>

**Instructor Note**: The function that this project refers to is the `split`function found in the reference code.

We've created a function to merge two sorted lists, so now we need to create the part of our algorithm that recursively splits the input list in half until each half only has one element in it.

Write a function that prints the input list if it has 1 or fewer things in it, and otherwise recursively calls itself on the first half and the second half of the list.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM10 PROJECT 3: MERGE SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM10-Merge-Sort?skipMigration=1>

Referencing the two processes that we have discussed so far, write a function that takes in an unsorted list and performs Merge Sort by recursively splitting the input list, and then merging both of the sorted halves of that input list.

We can do this by directly using the merge function we created earlier inside of our `mergeSort` function.

Can you create a version of this function that doesn't require an extra function? (This is the last function given in the reference code.)

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### MERGE SORT BIG-O ANALYSIS

Draw up the recursive call tree for an example list with 8 elements. (This amount makes it easy to cleanly split the original list.)

The root is a problem of size N, and it has subproblems of size n/2, which then have two subproblems each of size n/4, and so on. This gives us a tree of height log(n) with 2i lists on level i, where each list is of size n/(2i).

How much work does each recursive call do? Where is the work done? All of the work is done in the merging! The merging should take O(n) time, since we have to process at least half of the items.

Each level i does a total of `2^i^(n/2^i^) = n` work, so each level does n work! Well if there are log(n) levels, and each level does n work, this simply means the entire function does nlog(n) work. Finally, this is our answer!

So Merge Sort sorts a list in O(nlog(n)) time! That seems better than O(n^2^), but how much better? Show them on Desmos how slow nlog(n) grows in comparison to n^2^ and they should get the point of how this is a much better algorithm for sorting. (You can use the graph found here: <https://www.desmos.com/calculator/1nqrykz7jn>.)

Ask the student now in which cases we should use Merge Sort over the other sorting algorithms: the answer is not all the time! Merge Sort has better **asymptotic** runtime, which simply means for sufficiently large lists, Merge Sort will be faster than any O(n^2^) sorting algorithm. But what about small lists?

Turns out for small lists ~25 items, an algorithm like Selection Sort can outperform Merge Sort because of the overhead in the recursion.

This is actually what the built in `sort()` function does in many languages: it uses a different sorting algorithm depending on the size. This is a minor note, but a valuable one: we want the student to be able to reason very critically about which algorithms to use in which situation.
