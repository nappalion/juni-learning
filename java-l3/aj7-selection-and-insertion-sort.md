### SELECTION SORT 

Previously we've only worked with searching algorithms. Now we'll be moving on to **sorting algorithms**. Sorting algorithms do just what they sound like - they sort unsorted arrays.

Have the student brainstorm different ways to sort an array of numbers. Gently guide them towards **selection sort**; it's a good algorithm to start on because it's very straightforward.

Here are the steps to complete selection sort:

1.  Loop through the array to find the smallest element.
2.  Move the smallest element to the end of another array.
3.  Repeat the first two steps until the original array is empty and all the elements are sorted.

Selection sort gets its name from the fact that we select the smallest element each time.

### AJ7 PROJECT 1: SELECTION SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ7-Selection-Sort?skipMigration=1>

Help the student implement Selection Sort using two ArrayLists. Explain why we should use ArrayLists instead of arrays (we want to modify the size of the arrays).

Test out the implementation by creating an array of random numbers and sorting it. Feel free to show your student how to use the `java.util.Random` library to create random numbers with the `nextInt()` method.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### SELECTION SORT BIG-O ANALYSIS

When determining Big-O, we need to determine the worst case scenario, and then find the runtime of the statement that gets executed the most.

Since we go through the entire array each time, all cases are equally bad. This means every scenario is a worst case scenario!

The statement that gets run the most is within both nested loops. Suppose our array is of size n; in the first iteration of the outer loop, the inner will run n times; in the second iteration of the outer loop the inner will loop n - 1 times (since the array is one element smaller); this continues until the inner loop runs just once. The total number of iterations of the inner loop is n + (n - 1) + (n - 2) + ... + 1, which the student may recall being equivalent to O(n^2).

A Big-O of O(n^2) means that we call selection sort a **quadratic time** sorting algorithm.

Now that we are dealing with sorting algorithms, we can concern ourselves with another aspect of Big-O analysis: the memory usage. If we implement Selection Sort out-of-place, we take an array of n elements, and then we create a new array of n elements; this means our memory (or space) complexity is O(n), because we made an entirely new array with n elements.

How can we save memory? Usually this can be done by editing the array in-place, meaning we don't create a new data structure and simply edit the inputted array. This would make our space complexity O(1).

### INSERTION SORT

**Insertion sort** is another simple sorting algorithm. It gets its name from the way that we insert each element into the correct position, regardless of whether it's the smallest or biggest.

Insertion sort is similar to how someone might sort playing cards in their hand. If a card is in the correct place we leave it how it is. If it's not, we insert it into the correct position.

Here are the steps to complete insertion sort:

1.  For each element:
2.  Determine if the element is in the correct position.
3.  If it is, leave it where it is.
4.  If it isn't, swap it with adjacent elements until it's inserted into the correct place.

How is insertion sort different from selection sort? In selection sort, we always pick the smallest element and place it at the end of the sorted array. In insertion sort, we simply pick the next element, regardless of whether it's the smallest or the biggest. Then we insert it into the correct place.

### AJ7 PROJECT 2: INSERTION SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ7-Insertion-Sort?skipMigration=1>

Implement insertion sort in-place. Explain why we can use an array instead of an ArrayList. You may also need to explain why we should start sorting at the second element instead of the first (the first element is already sorted).

Test your algorithm on different sets of numbers. Talk about which set would be the easiest or hardest to sort: an already sorted array, an array in descending order, an array that's completely random, etc.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### INSERTION SORT BIG-O ANALYSIS

When determining Big-O, we need to determine the worst case scenario, and then find the runtime of the statement that gets executed the most.

Brainstorm with the student to determine the worst case scenario (Hint: It would involve lots of swaps).

The worst case scenario is when we start with an array in descending order (a sorted array that has been reversed). This would cause us to perform the maximum number of swaps to insert each number into the correct place.

In the worst case, the first iteration of the outer loop would perform 0 swaps (assuming we start at index 0). In the second iteration, it would perform 1 swap; then 2, then 3 and so on until it performs n - 1 swaps. This is the sum 1 + 2 + 3 + ... + n - 1 which we showed is O(n^2).

A Big-O of O(n^2) means that insertion sort is another quadratic time sorting algorithm. It's in the same category as selection sort!

So is insertion sort just as slow as selection sort? Consider the best-case scenario, when our input array is almost completely sorted (for example, [1, 2, 4, 3, 5]) Then insertion sort actually does better because it does very little swapping; so if we ever find ourselves in a situation where we have an array that is almost sorted, this is a great algorithm for that!

How about the space complexity? Again, if we're creating a new output array our space complexity would be O(n). If we implement it in-place it would be O(1).

### AJ7 SUPPLEMENTAL PROJECT 1: BIGGEST TO SMALLEST BOOKSHELF 

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ7-Biggest-to-Smallest-Bookshelf?skipMigration=1>

It's time to organize your bookshelf. You want to organize them from biggest to smallest, but because you have so many books, you want to write a program that can help you out. Write a program that asks the user for the number of books they own, and then asks them for the number of pages in each book. Make sure to save all the book sizes in an ArrayList. Then write a method that uses selection sort to sort the book sizes from biggest to smallest! Print out the result.
