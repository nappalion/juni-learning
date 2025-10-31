### BUBBLE SORT INTRODUCTION

Bubble Sort is another simple way to sort a list. We start at the beginning of the list, and swap the first element and the second element if the first is larger than the second. We then compare the second element to the third element, and swap them if the first is larger than the second.

We repeat this process until we get to the end of the list. This is one "pass". We have to make n passes through the list, where n is the length of the list, in order to sort the list completely.

Annotate the screen to show the student an example of how Bubble Sort works.

For some helpful animations, try using <https://visualgo.net/en/sorting>.

### AM9 PROJECT 1: BUBBLE SORT

SOLUTION LINK :<https://repl.it/@JuniLearning/AM9-Bubble-Sort?skipMigration=1>

Have the student implement bubble sort. Start by just implementing one pass through the list. Make sure the student understands why a temporary variable needs to be created in order to make the swap. Print out the updated list at the end of the pass.

Now, update the algorithm to make n passes through the list. Remember, we have to use a nested for loop to do this.

Test out the algorithm by creating a list of random numbers and sorting it.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### BUBBLE SORT BIG-O ANALYSIS

The idea of Bubble Sort is that the largest item makes its way to the end of the list, such that the right-handside of a list ends up containing the sorted elements. This is done through multiple adjacent comparisons and swaps.

For example, let's say that our list has 7 items. We would make 7 comparisons just for the first pass to move the largest element to the end of the list. Because each pass follows the exact same steps, we know we will be making 7 comparisons for the second pass, 7 comparisons for the third pass, and so on.

Adding all of these comparisons together, we get 49 total comparisons that need to be performed to result in a fully sorted list. This is the same as 7\*7, or the number of items multiplied by the number of comparisons. This means the time complexity for this algorithm is O(n^2^), similar to the algorithms we have previously discussed.

Ask the student if they can think of a way we can make the program more efficient. Hint: we know that after each pass, the right-handside of the list gets one more fully sorted item.

Discuss how to create an early cut-off with the student, so that the program doesn't make unnecessary comparisons with items that are already sorted.

By nature Bubble Sort is more efficient in regard to space complexity, since we sort the input list in-place (rather than creating a new list).

All the sorting algorithms we've done so far have been O(n^2^) which is pretty slow. Naturally, we'd like to find something faster. In later classes, we'll see two more algorithms that might seem very strange at first, but we'll see that they offer radical improvements to our runtime.

### AM9 PROJECT 2: BASEBALL ANALYTICS

PROJECT LINK:<https://repl.it/@JuniLearning/AM9-Baseball-Analytics-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AM9-Baseball-Analytics?skipMigration=1>

Use your sorting algorithm to sort through different statistics of 10 baseball superstars. They don't have to be real statistics, and they don't have to be baseball players! Have the student create 10 lists that contain a name followed by a few sortable characteristics.

If the student would rather not create their own statistics, they can use the ones provided in the starter code.

Modify your Bubble Sort algorithm to accommodate these characteristics. It needs to know which items in the list to sort. It should also return a list of names rather than the entire list representing the baseball player.

Print out the leaderboard for Average, Home Run, and RBI. Different statistics should have different orders!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
