### BUBBLE SORT 

**Bubble sort** is another simple way to sort an array. It gets its name from the fact that the biggest elements always "bubble up" to the top.

Here are the steps to complete bubble sort:

1.  Swap the first and second elements if they're in the wrong order.
2.  Repeat this process with the second and third elements, then the third and fourth elements, and so on until the end of the array
3.  Repeat the first two steps as many times as there are elements in the array!

Annotate the screen to show the student an example of how bubble sort works.

- Explain that a **pass** is when we go all the way through the array once.
- Emphasize that at the end of each pass the biggest number always bubbles up to the top.

### AJ8 PROJECT 1: BUBBLE SORT IMPLEMENTATION

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ8-Bubble-Sort>

Have the student implement bubble sort. Start by just implementing one pass through the list.

Make sure the student understands why a temporary variable needs to be created in order to make the swap.

Print out the updated list at the end of the pass. Then, update the algorithm to make n passes through the list. Remember, we have to use a nested for loop to do this.

Because an element gets sorted every time we make a pass, we can repeat the inner loop less and less as we go on. Brainstorm a way to implement this with your student.

- One way is to have the outer loop count down from the second to last element, and then have the inner loop count up to the outer loop's counter.

Test out the algorithm by creating an array of random numbers and sorting it.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### BUBBLE SORT BIG-O ANALYSIS

The idea behind bubble sort is that the largest item makes its way to the end of the array, such that the right-hand side of an array ends up containing the sorted elements. This is done through multiple adjacent comparisons and swaps.

For example, let's say that our array has 7 items. We would make 7 comparisons just for the first pass to move the largest element to the end of the array. Because each pass follows the exact same steps, we know we will be making 7 comparisons for the second pass, 7 comparisons for the third pass, and so on.

Adding all of these comparisons together, we get 49 total comparisons that need to be performed to result in a fully sorted list. This is the same as 7\*7, or the number of items multiplied by the number of comparisons.

This means the time complexity for this algorithm is O(n^2), another quadratic time sorting algorithm! However, bubble sort is considered the slowest of the quadratic time sorting algorithms. Generally speaking, selection sort is the most intuitive, insertion sort is the fastest, and bubble sort is the one everyone knows about but never likes to use. It's good to be familiar with it though!

If you haven't already, ask the student how we can make the program more efficient. Hint: we know that after each pass, the right-hand side of the array gets one more fully sorted item.

- Discuss how to create an early cut-off with the student, so that the program doesn't make unnecessary comparisons with items that are already sorted.

By nature bubble sort is more efficient in regard to space complexity, since we sort the array in-place (rather than creating a new list).

All the sorting algorithms we've seen so far have been quadratic, O(n^2) algorithms which are pretty slow. Naturally, we'd like to find something faster. We'll see one more algorithm that might seem very strange at first, but that offers radical improvements to our runtime.

### AJ8 PROJECT 2: ALPHABETICAL ORDER

PROJECT LINK:<https://repl.it/@JuniLearning/AJ8-Alphabetical-Order-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ8-Alphabetical-Order?skipMigration=1>

Help your student adjust their bubble sort method so that it sorts a list of Strings into alphabetical order, and to use ArrayLists instead of arrays.

Make sure to explain how to use the String `compareTo()` method.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
