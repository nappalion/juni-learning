### BINARY SEARCH

**Binary search** is another searching algorithm in which we repeatedly search in the middle of an array, split it in half, and then search in the half the target could be in.

It will be helpful to give an example of binary search. Consider the process of trying to look up a word in a physical dictionary, or playing a game in which you have to guess the number someone else is thinking of. In either case, explain how it's faster to use binary search than linear search.

Here are the steps to complete binary search:

1.  Make sure that the array is sorted. Binary search only works on sorted arrays!
2.  Search for the target in the middle of the sorted array.
3.  If the target is smaller than the middle, split the list in half and search in the lower half. If the target is greater than the middle, split the list in half and search in the upper half.
4.  Repeat steps 2-3 until the target is found, or the sublist you're searching in is empty.

Ask your student if they know why binary search only works on sorted lists (there would be no way to determine what half the target would be in if they weren't sorted).

View Aditi's Code

### AJ6 PROJECT 1: BINARY SEARCH WITH ITERATION

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ6-Binary-Search-with-Iteration?skipMigration=1>

Help the student understand that we'll need to keep track of the lower and upper bounds of the array. Instead of literally splitting the array in half, we'll move one of the bounds past the midpoint.

Start by comparing the target with the middle element. If they're the same, we found the target on the first try! If they're not, check if the target is less than or greater than the middle and move one of the bounds accordingly.

Now how do we keep finding new midpoints? We need to use a while loop and keep updating the lower, upper, and middle indices.

The student may have trouble coming up with a condition for the while loop, so go through some simple examples until they come up with the correct one: `lower <= upper`.

Test out the algorithm by creating a sorted array and searching for a specific number.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

View Aditi's Code

### AJ6 PROJECT 2: BINARY SEARCH WITH RECURSION

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ6-Binary-Search-with-Recursion?skipMigration=1>

Before you begin, help the student see the big picture; brainstorm how we might split the problem into a smaller problem of the same type. There are two main ways to solve this problem:

- In-place: pass the same array to the recursive method each time, but also include the lower and upper bounds.
- Out-of-place: pass a different array to the recursive method each time by literally splitting the array in half. This strategy doesn't require you to pass in lower and upper bounds, but it won't be able to return the index of the element if it's found. To implement it this way, you'll need to show the student how to create a new subarray with `Arrays.copyOfRange()`.

Start by implementing the base case, and then work on the recursive case. If you choose to implement it in-place, it will be very similar to the iterative binary search we created earlier.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### BINARY SEARCH BIG-O ANALYSIS

Have the student brainstorm what the worst case would be for this algorithm; some acceptable answers might include: The target number is...

- Bigger than everything in the array
- Smaller than everything in the array
- Simply not in the array!

Let's say that our array is of size n and we're in the worst case scenario. After the first recursive method call, we're now solving a problem of size n/2 after doing constant work (looking at the middle item).

That problem leads to a problem of size n/4, and that leads to a problem of size n/8, and so on until we reach the base case, which is an array of length 0.

How many times do we need to decrease n by a factor of 2 to get to 0? This is the definition of logn (recall the function analysis project). This means that our runtime only increases by 1 every time the input doubles!

We get O(logn) for binary search, which grows very slowly! This means our algorithm is faster than linear search! Note that this is true for both the recursive and the iterative algorithms.

Does this algorithm also work for unsorted arrays?

- Have the student reason about it and then check their educated guess with some examples. It should not reliably work.

View Aditi's Code

### AJ6 PROJECT 3: PRECISE SQUARE ROOTS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ6-Precision-Square-Root?skipMigration=1>

Make sure that your student conceptually understands what we need to do. Draw out an example of how we might find the square root of a random number, say 5.

We can think of our answer as being between two bounds - a lower and upper bound. For example, in the case of the square root of 5, our lower bound would be 0 and the upper bound would be 5. The square root must always be between these two bounds.

To find a square root, we can follow a process similar to Binary Search! First we'll find the number in the middle of the two bounds, square it, and see if it's bigger or smaller than the target. (In the case of 5, the middle number would be 2.5. The square of 2.5 is 6.25, which is bigger than 5.)

Then we'll split our range in half. If the number was bigger than the target, that means we need to look in the lower half of the range, which means we'll move the upper bound down to the middle. If the number was smaller than the target, that means we need to look in the upper half of the range, so we'll move the lower bound up to the middle. (6.25 is bigger than 5, so we'd move the upper bound to 2.5.)

Finally we'll repeat this process until the range, or the difference between the two bounds, is very small. That means that we've honed in on the correct answer! The more times we split the range in half, the more precise our answer will be.

Discuss the difference between our algorithm and the `Math.sqrt()` builtin feature in Java. Why can this one be more useful? How can we adjust this algorithm to alter the preciseness of the decimal?

**Instructor Note:** It's helpful to explain how scientific notation works when measuring the distance between the two bounds (ex. 1.00 x 10^(-6) is written 1e-6)

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
