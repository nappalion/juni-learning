### SETS

A **set** is another data type in Python that is similar to a list, but it is unordered and each element in a set can only appear once.

Show the student how to create an empty set with `x = set()` and again how to iterate through a set with `for item in x:`. Notice that we cannot use `for i in range():` to iterate through a set.

Also show the student how to use the `add()` and `remove()` functions. Once there are a few items in the set, show the student that `len()` can also be used to get the size of a set. Also show the student how to print a set with `print(x)`.

Show the student how to compare sets using the `union()` and `intersection()` functions.

Finally, show the student how to check if an element exists in a set with `if item in x:`.

### PS9 PROJECT 1: SETS PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Sets-Practice?skipMigration=1>

**Instructor Note**: Have your student describe each section of their code, for practice with commenting.

Create two sets. In each set, add 5 different random numbers between 1 and 10. Then, print out these two sets, the union of these two sets, and the intersection of these two sets.

For your second random set, either print out "The number 1 is inside the second set" or "The number 1 is not inside the second set"

Ask the user for a word. Then, use a set to print out all of the unique letters in the word and the number of unique letters in the word.

Ask the user for another word. Print out the letters these two words have in common.

Write a function that takes in a set of numbers and returns a set with only the even numbers from that set.

Write a function that takes in a set of words and returns a set with only the words that have 3 letters in them.

**Instructor Note**: If you think your student may benefit from some review before attempting the Wheel of Fortune Project next, feel free to first complete the Check In #2 module and come back to Wheel of Fortune afterward.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS9 PROJECT 2: WHEEL OF FORTUNE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Wheel-of-Fortune?skipMigration=1>

We've now covered many fundamental concepts in Python: variables, loops, conditionals, functions, lists, dictionaries, and sets. Great work! We're going to start working on some larger games and projects to help us understand how all of these pieces work together.

Show the student the demo. When we try these projects out, we want to start thinking about the order of the different steps we'll need to take in our program. We'll also want to think through the types of data structures we'll want to use to store different variables, and where we'll want to use loops or conditionals.

Together, start writing out the different steps for building the program, as comments in the student's code. We've provided some example steps below. Do *not* provide these steps directly to the student - the process of coming up with the steps themselves is just as critical as writing the actual program.

1\. Create a variable to store the word and a variable to store the number of guesses remaining.

2\. Create a set and fill it with all of the letters in the word.

3\. Create an empty set to store all of the correct letters the user has guessed.

4\. Welcome the user to the game and tell them how many guesses they have.

5\. Print out the current state of the word with \_ for blanks and the guessed letters in the correct positions.

6\. Ask the user for a guess and decrease the number of remaining guesses.

7\. Check if the letter is in the word, if so add it to the set.

8\. Check if the player has won by comparing the length of the set with all of the correct letters with the length of the set with all of the letters the user has guessed correctly.

9\. Check if the player has lost by running out of guesses.

10\. Repeat steps 5-9 until we need to stop.

Bonus #1: Only decrease the number of guesses remaining when the user guesses the letter incorrectly!

Bonus #2: If the user does not guess the word correctly by the end of the game, reveal the word to the user!

Bonus #3: Allow the user to type in the whole word to guess the whole word instead of just one letter!

Bonus #4: Instead of hard-coding the correct word, create a list of possible words and have the computer select a random one at the beginning of the game!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS9 SUPPLEMENTAL PROJECT 1: CLASS REGISTRATION

PROJECT LINK:<https://repl.it/@JuniLearning/PS9-Class-Registration-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Class-Registration?skipMigration=1>

When students enroll in their classes for the semester, their names are appended to a list for each class. However, the system mistakenly does not prevent students from enrolling in a class multiple times if they resubmit the form, so several students appear on a class list multiple times. Write a program that, given the lists for each class, prints out the actual number of students enrolled in each class after the duplicates have been removed.

MEDIUM

### PS9 SUPPLEMENTAL PROJECT 2: CLASS REGISTRATION II

PROJECT LINK:<https://repl.it/@JuniLearning/PS9-Class-Registration-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Class-Registration-II?skipMigration=1>

When students enroll in their classes for the semester, their names are appended to a list for each class. However, the system mistakenly does not prevent students from enrolling in a class multiple times if they resubmit the form, so several students appear on a class list multiple times, in the order they submitted the form. The system also does not properly waitlist students, as each class has a maximum enrollment of 6 students.

Write a program that, given the lists for each class, prints out who is on the waitlist for each class. Note that if a student was within the first six students to sign up, even if their name is on the list later, they should be enrolled in the class.

MEDIUM

### PS9 SUPPLEMENTAL PROJECT 3: FAVORITE FOODS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Favorite-Foods?skipMigration=1>

Get to know your instructor better! Both you (the student) and the instructor will enter five of your favorite foods. Then, your program should print out which favorite foods you both share. Be careful with spelling though - if you spell the same food differently, then the computer will think you mean different things!

Challenge: Also have your program print out which foods only you like, and which foods only your instructor likes.

MEDIUM

### PS9 SUPPLEMENTAL PROJECT 4: SOCCER NATIONALITIES

PROJECT LINK:<https://repl.it/@JuniLearning/PS9-Soccer-Nationalities-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Soccer-Nationalities?skipMigration=1>

You are given a dictionary of some of the players on the soccer team FC Barcelona and their nationalities. Use the information in the dictionary to print out the number of different countries the players on the team come from. Then, print out these countries.

MEDIUM

### PS9 SUPPLEMENTAL PROJECT 5: DEBUGGING SETS

PROJECT LINK:<https://repl.it/@JuniLearning/PS9-Debugging-Sets?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS9-Debugging-Sets-Solution?skipMigration=1>

Your friend, Kant D. Bugg, is learning how to use sets and wrote a script for the game Capture the Flag. The script keeps track of who is on the field and who is in jail during the game. Unfortunately, his script has some bugs in it. Help Kant find the bugs and get his script running!

Each time you run the code, read the error messages in the console. Each message will tell you which line to look for a bug, and even give you a hint about what the bug is. After you find and fix the bug, run the code again. Read the new error message and find the next bug, until the program runs fully! If you can't remember how to fix a certain line of code, look at one of your past projects for an example.
