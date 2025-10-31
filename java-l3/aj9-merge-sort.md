### MERGE SORT

**Reference Code**: <https://repl.it/@JuniLearning/AJ8-Merge-Sort>

**Instructor Note:** Merge Sort has been divided into two separate projects: the splitting part and the merging part. You're welcome to skip directly to the integrated version of Merge Sort in the reference code, or you can work through the `merge()` and `split()` methods separately.

Up until this point we've only seen quadratic time sorting algorithms like selection sort, insertion sort, and bubble sort. These algorithms work well with small arrays, but they're too slow for big ones.

**Merge sort** is a more complex sorting algorithm, but it's faster at sorting large arrays. Merge Sort uses recursion to divide and conquer. It works by repeatedly splitting an array in half until we can't split it anymore. Then it merges all the sorted arrays back together.

Here are the steps to complete merge sort:

1.  If the array only has one element, return it how it is (it's already sorted). Otherwise split it in half.
2.  Sort both halves using Merge Sort (start over at step 1 for each half).
3.  Merge the sorted halves back together.

Visually walk the student through the entire algorithm [here.](https://www.hackerearth.com/practice/algorithms/sorting/merge-sort/visualize) Alternatively, you can draw a recursive tree to show the same process.

Implementing merge sort is a complex process so we'll be doing it in parts. First we'll write a method that merges two sorted arrays together. Then we'll write a method that splits an array into arrays of size 1. Finally we'll put the two together to implement merge sort!

### AJ9 PROJECT 1: MERGE METHOD

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ9-Merge?skipMigration=1>

**Instructor Note:** The method that this project refers to is the `merge()`method found in the reference code.

Ask the student, "How can we efficiently merge two arrays together?". They might suggest adding one array behind the other: this is a very common mistake!

Guide them further by asking, "If you had to figure out the first element of the sorted list, which one would it be?". This should get them thinking about comparing the first items of the sublists!

Guide the student to compare the first elements in either array, and then move the smaller of the two to the merged array.

The student may struggle when one array runs out of items but the other still has some. Walk through some examples until they understand that the rest of the other array should be added.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ9 PROJECT 2: SPLIT METHOD

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ9-Split?skipMigration=1>

**Instructor Note:** The purpose of this method is to give the student intuition about how to split an array in the final Merge Sort algorithm, but it isn't actually used as a helper method.

We've already created a method to merge two sorted functions; now we need to practice recursively splitting the array in half until each subarray only has one element!

Show the student how to use `subList()` to create a subList from an ArrayList.

Write a method that prints the array if it has 1 or fewer elements, and otherwise recursively calls itself on the first and second halves.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ9 PROJECT 3: MERGE SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ9-Merge-Sort?skipMigration=1>

Have the student implement merge sort. Start by recursively splitting the array in half until we get n subarrays of length 1. Instead of calling `merge()` on the pairs, just print the resulting array (this should look similar to the `split()` method you wrote earlier).

Then, write the `merge()`helper method that merges two sorted arrays together. Use this method to merge the two halves.

Test out the algorithm by creating an array of random numbers and sorting it.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### MERGE SORT BIG-O ANALYSIS

Draw the recursive tree for an array with 8 elements. (This amount makes it easy to cleanly split the original list.)

The root is of size n, which has subproblems of size n/2, which then have two subproblems each of size n/4, and so on. This gives us a tree of height log(n) with 2i arrays on level i, where each array is of size n/(2i).

How much work does each recursive call do? Where is the work done? All of the work is done in the merging! The merging should take O(n) time, since we have to process at least half of the items.

Each level i does a total of 2i(n/2i) = n work, so each level does n work! Well if there are log(n) levels, and each level does n work, this simply means the entire method does nlog(n) work. Finally, this is our answer!

So merge sort sorts a list in O(nlogn) time! We call this **log-linear** time. That seems better than O(n^2), but how much better?

- Show them on Desmos how slow O(nlogn) grows in comparison to O(n^2) and they should get the point of how this is a much better algorithm for sorting (you can use the graph found [here ](https://www.desmos.com/calculator/1nqrykz7jn))

Merge sort has better **asymptotic runtime**, which means that for sufficiently large lists, Merge sort will be faster than any O(n^2) sorting algorithm. However, merge sort isn't always faster. For small lists (~25 items), an algorithm like selection sort can outperform merge sort because of the overhead from recursion.

**Overhead** is the extra time and memory that's required to set something up. Recursion generates a little time overhead, and even more memory overhead.

To account for overhead, the built-in sorting function in many languages actually uses a different sorting algorithm depending on the size. They'll use a quadratic time sorting algorithm for small arrays, and a log-linear time sorting algorithm for bigger ones!

- **Instructor Note:** This is a minor note, but a valuable one: we want the student to be able to reason very critically about which algorithms to use in which situation.
