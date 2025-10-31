### BINARY SEARCH INTRODUCTION

Different searching algorithms become useful when certain conditions are met. An algorithm that we will take a look at works when a list is already sorted.

Consider the process of trying to look up a word in a physical dictionary. Dictionaries can be pretty long, so we probably don't want to just look on every page starting from the beginning until we find it. Does that sound like any search algorithm that you have seen before? (Linear Search)

Brainstorm with the student a more efficient way of finding a word in a dictionary. Gently guide them toward the idea of opening to the page that's approximately in the middle; if our word comes before the words on that page alphabetically, then we can rule out the entire second half of the dictionary!

We can repeat this process with the first half of the dictionary by flipping to the page that's roughly in the middle of the half that we haven't ruled out yet. If the word we're looking for comes after the words on that page, then we can rule out another half of the remaining pages!

Continue to talk through this process with your student until they come to the realization that this process is **recursive**: we perform an action, reduce the size of our input, and perform the process again until we reach an answer (either we find the word or determine that it's not in the dictionary).

This process is called **Binary Search**, because each step of the searching process cuts the input size in half. We can extend this reasoning to a sorted list of numbers by looking at the number located at the middle index, and then checking which half of the list we can ignore.

### AM7 PROJECT 1: BINARY SEARCH IMPLEMENTATION

SOLUTION LINK :<https://repl.it/@JuniLearning/AM7-Binary-Search?skipMigration=1>

Have the student implement the iterative version of binary search.

Note: the student may have trouble coming up with a condition for the while loop, so go through some examples with lists of length 0 through 3 and they should be able to come up with the correct one (`low <= high`).

Now, have the student implement the recursive version of binary search. Start with the base case (an empty list) and work towards the recursive case of dealing with the two halves. The student may need a reminder of how to slice a list.

- `myList[i:]` will grab the items starting at and including index i, all the way to the end of the list (the first index is *inclusive*).
- `myList[:i]` will grab the items starting at index 0 all the way up to but not including i (the second index is *exclusive*).

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### BINARY SEARCH BIG-O ANALYSIS

Have the student brainstorm what the worst case would be for this algorithm; some acceptable answers would include that the item we are searching for is bigger than everything in the list, smaller than everything, or simply not in the list.

Let's say our list is of size n and we're in the worst case. After the first call of the function, we are now solving a problem (searching the right half of the list) of size n/2 after doing constant work (looking at the middle item).

That problem leads to a problem of size n/4, and that leads to a problem of size n/8, and so on until we reach the base case, which is a list of length 0.

How many times do we need to decrease n by a factor of 2 to get to 0? This is the definition of log(n) (recall the function analysis project).

We get O(log(n)) for Binary Search, which grows much more slowly! This means our algorithm is faster than Linear Search! Note that this is true for both the recursive and the iterative algorithms.

Does this algorithm also work well for unsorted lists? Have the student reason about it and then check their educated guess with some examples. It should not reliably work.

### AM7 PROJECT 2: REVERSE NUMBER GUESSER

SOLUTION LINK :<https://repl.it/@JuniLearning/AM7-Reverse-Number-Guesser?skipMigration=1>

**Instructor note**: if the student is already familiar with the Number Guesser project (it may have been completed as a supplemental project in a previous course), then you can refer to it when explaining this project. If the student is unfamiliar with it, then you may consider working through that supplemental project first.

You may have previously created a game where the user had to guess the computer's randomly picked number. Now we're going to write a program where the computer tries to guess the user's number!

What's the most efficient strategy for the computer to guess the user's number? By now it should be apparent that a Binary Search strategy would be more efficient than simply counting up from 1.

Let the student demo the solution without viewing the code, and then have the student outline the necessary steps to create the project.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM7 PROJECT 3: RUNTIME COMPARATOR

SOLUTION LINK :<https://repl.it/@JuniLearning/AM7-Runtime-Comparator?skipMigration=1>

Is Binary Search really faster than Linear Search? Let's find out. Write a new program and copy in your iterative algorithms for both Binary Search and Linear Search.

Create a list of 10,000 random numbers between 0 and 10,000. Run Linear Search 1,000 times (searching for a different random number each time) and keep track of how long it takes. Similarly, run Binary Search 1,000 times, keeping track of how long it takes. Which one is faster? By how much? What if we did 10,000 times? What about 100?

We can keep track of the amount of time that something took by using a variable to store the value returned by `time.time()` right before an algorithm begins, and then subtract that value from the number returned by `time.time()` right after an algorithm ends. (If the student is curious, `time.time()` returns the number of seconds that have elapsed since January 1st, 1970.)

**Instructor note**: Keep in mind that Linear Search should take about 24 seconds when scaled to a list of 10,000 elements.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM7 SUPPLEMENTAL PROJECT 1: NUMBER GUESSER

SOLUTION LINK :<https://repl.it/@JuniLearning/AM7-Number-Guesser?skipMigration=1>

Do you remember what we learned about last session? Should have covered linear search Big-O runtime analysis. How do we usually measure the efficiency of an algorithm? Can you give me an example of a process that has O(n^2^) complexity?

Have the student try to come up with an algorithm that makes sure that they can guess the correct number within 7 tries. Obviously the student may be able to correctly guess the number without using Binary Search if they are lucky. Reinforce the idea that the goal is to correctly guess the number within 7 guesses for *any* number.
