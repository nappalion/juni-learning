### PS10 PROJECT 1: TODO LIST

SOLUTION LINK :<https://repl.it/@JuniLearning/PS10-Todo-List?skipMigration=1>

Show the student the demo. Start thinking about the order of the different steps we'll need to take in our program. We'll also want to think through the types of data structures we'll want to use to store different variables, and where we'll want to use loops or conditionals.

Together, start writing out the different steps for building the program, as comments in the student's code. We've provided some example steps below. Do *not* provide these steps directly to the student - the process of coming up with the steps themselves is just as critical as writing the actual program.

1\. Create a list to store the different items on the todo list. (This means that duplicate tasks are allowed!)

2\. Ask the user which option they would like to select.

3\. If they select 1, ask the user for the task and add it to the list.

4\. If they select 2, ask the user for the task number and remove it from the list. (Remember that our list is numbered 1, 2, 3... but in programming we count indices 0, 1, 2...).

5\. If they select 3, end the program loop.

6\. Print out the updated todo list! Make sure to number it 1, 2, 3...

7\. Repeat steps 2-6 until we need to stop.

Bonus #1: If the user picks an invalid task number to remove, have the program print an error message instead of erroring out.

Bonus #2: Add a new feature as option 4 that allows the user to select one task to prioritize. Reorder the list so that the selected task goes first!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

Note: You may have to introduce your student to the  `list.remove(element)` to complete this project. Show them the difference between  `list.remove(element)` and  `list.pop(index)`. Ask your student which function they think would better for this project.

### PS10 SUPPLEMENTAL PROJECT 1: US CAPITALS QUIZ

PROJECT LINK:<https://repl.it/@JuniLearning/PS10-US-Capitals-Quiz-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS10-US-Capitals-Quiz?skipMigration=1>

Make a quiz game that tests the user on their US capitals! The starter code reads in a list of states stored in the variable `states` and their corresponding capitals stored in `capitals`. Make the game continuously quiz the user on the capital of a random state until they answer incorrectly, and at the end print out their score! As a bonus, you can add in a reverse option to guess the state, given the capital.

WARMUP

### PS10 SUPPLEMENTAL PROJECT 2: FIELD DAY

SOLUTION LINK :<https://repl.it/@JuniLearning/PS10-Field-Day?skipMigration=1>

Today is field day, and your class is going to compete against another class in two games: kickball and capture the flag. Your classmates have asked you to write a program that will help them keep track of who is on the kickball team and who is on the capture the flag team. Your program should allow your classmates enter their names one at a time and choose whether they would like to be on the kickball team, the capture the flag team, both, or neither. At the end of the program, it should print out the roster for both teams. For simplicity, assume there are exactly 10 people in your class.

MEDIUM

### PS10 SUPPLEMENTAL PROJECT 3: FIELD DAY II

SOLUTION LINK :<https://repl.it/@JuniLearning/PS10-Field-Day-II?skipMigration=1>

This time, for field day, we have the names of 10 classmates stored in a list. We are going to randomly allocate 5 players into Team Red and 5 players into Team Blue. Write a program that randomly chooses one player from the remaining players to Team Red, and then one to Team Blue. Print out the roster for each time after each round of picking, and then print out the number of players remaining.
