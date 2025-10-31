### LISTS

Which data types have we discussed so far? We've talked about integers, strings, and booleans. What do you think a list is?

A **list** is an ordered list of integers, strings, or booleans. Show the student how to create an empty list with `myList = []` and how to iterate through a list with `for x in myList:`. Discuss the difference between using `for x in myList:` and `for x in range(0, len(myList)):` to iterate through a list.

Show the student how to use the `append()` and `remove()` functions.

Show the student how to print a list with `print(x)`.

Show the student how to check whether an element exists inside a list with `if x in list:`.

### PS6 PROJECT 1: LISTS PRACTICE

SOLUTION LINK :<https://replit.com/@JuniLearning/PS6-Lists-Practice-1>

**Instructor Note**: Have your student describe each section of their code, for practice with commenting.

Create a list called `nums`. Add the numbers 10 to 0 to the list using a loop. Then, print out `nums`.

Ask the user for a word. Create a list of all of the letters in the word. Then, print out the list.

Create a list of all of the perfect squares between 1 to 10,000. Then, print out the list.

Take your list of perfect squares and remove the numbers between 2000 and 3000. Then, print out the list.

Copy and paste your factorial function from PS5 Project 1: Functions Practice. Use this function to create a list of all the factorials from 1! to 25!. Then, print out the list.

Write a function that takes in a list and returns the sum of the numbers. Then, use this function to print out the sum of your list of factorials.

Challenge: Write a function that takes in a list and returns the largest number in the list. Don't forget that lists can have all negative numbers! Then, use this function to print out the largest number in your list of factorials.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS6 PROJECT 2: BUILD A SONG

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Build-a-Song?skipMigration=1>

**Instructor Note**: For this particular project, there is important starter code that should be loaded as soon as the student opens the project in their Juni Learner Portal for the first time. If for some reason it does not appear, you can have the student open the solution link on their computer and paste in the code as their starter file.

For these music-related projects, we're going to use a Python module called `pysynth`. Remember, importing Python modules gives us functionality in our code that isn't built into Python.

Have the student run the starter code. Look at the file that is created! We can listen to this file. What do you think the code in this project is doing?

Examine the contents of the `potter` list with the student. What does each pair look like it represents? You can even try changing the list to re-generate the song. Discuss and experiment with the student until they understand that each pair (or tuple) is a note and its duration (e.g. 2 for half note, 4 for quarter note). If they're familiar with music, you can talk about how negative numbers are the dotted version of that note (e.g. -2 is for three beats). If they want to add a rest into their song, they can use the note 'r', although this can also be a good opportunity to go through the `psynth` documentation!

What does the `pysynth.make_wav()` function do? It turns the list into a song with a certain name! Make sure you put `.wav` as the file extension.

Have the student write the code to build their own song. They can pick the tune from a popular song, like Despacito!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS6 PROJECT 3: SONG GENERATOR

PROJECT LINK:<https://repl.it/@JuniLearning/PS6-Song-Generator-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Song-Generator?skipMigration=1>

**Instructor Note**: For this particular project, the starter code just serves as a reminder to not click on the wav file (in the left menu) until the program has finished running.

Show the student the Song Generator demo. What type of loop are we going to use to keep asking the user for new notes? How are we going to save our notes?

Have the student build their own Song Generator. Advanced students can ask the user for the note and then ask for a duration each time.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS6 SUPPLEMENTAL PROJECT 1: TOWER OF TERROR

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Tower-of-Terror?skipMigration=1>

This Halloween, the ogres have invented a new ride: the Tower of Terror! They are very excited to test out their new ride. Each car in the Tower of Terror can hold up to 10 ogres. To make sure the ride is safe, the ogres need to make sure the riders' weights are distributed evenly. Help the ogres by first writing a function that asks the leader of the ogres to enter each of their rider's weights. The function should return this list. Then, print out the list of weights, the sum of the weights, and the average weight.

CHALLENGING

### PS6 SUPPLEMENTAL PROJECT 2: BASKETBALL STARS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Basketball-Stars?skipMigration=1>

A common benchmark for a standout performance in a basketball game is a "triple double." In this program, we define a triple double as when a player achieves at least 10 points, rebounds, and assists in a single game. (In reality, this statistic also includes steals and blocks.) Write a program that stores the number of points, rebounds, and assists five players accumulated in a game, and print out which players achieved a triple double.

Hint: Lists can contain more lists! In this program, you should have one list that holds five sublists. Each sublist should be initialized with three zeros (essentially open slots), to represent each stat. The slots will be filled in as the user inputs the game-related data.

MEDIUM

### PS6 SUPPLEMENTAL PROJECT 3: STOCK TRADER

PROJECT LINK:<https://repl.it/@JuniLearning/PS6-Stock-Trader-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Stock-Trader?skipMigration=1>

The New York Times wants to publish the stock prices of some big companies, but they're not sure which numbers to publish. They have a list for each company of the most recent stock trade prices, stored from least to most recent in the starter file. Print out the most recent price for each company, and the average (mean) price for each company.

WARMUP

### PS6 SUPPLEMENTAL PROJECT 4: DOG BREEDS

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Dog-Breeds?skipMigration=1>

Create a list of all the dog breeds you can think of! Then, loop through the list, and for each breed, print out "A **\_** is a dog breed. Its name starts with the letter **, and its name has ** letters in it."

MEDIUM

### PS6 SUPPLEMENTAL PROJECT 5: CARD SHUFFLER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Card-Shuffler?skipMigration=1>

Write a function `shuffle(numShuffles)` which first generates an ordered list of 52 playing cards, as such: [1,1,1,1,2,2,2,2,...,13,13,13,13]. Then, randomly choose two positions within the deck and swap the two cards at these two position. Do this `numShuffles` number of times, and then print out the resulting shuffled deck. Call this function with 10, 50, 100, and 500 shuffles and notice at what point the deck seems randomly shuffled!

MEDIUM

### PS6 SUPPLEMENTAL PROJECT 6: DEBUGGING LISTS

PROJECT LINK:<https://repl.it/@JuniLearning/PS6-Debugging-Lists?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS6-Debugging-Lists-Solution?skipMigration=1>

Your friend, Kant D. Bugg, is learning how to use lists and wrote a script to ask his friends what kind of ice cream he should get for his upcoming birthday party. Unfortunately, his script has some bugs in it. Help Kant find the bugs and get his script running!

Each time you run the code, read the error messages in the console. Each message will tell you which line to look for a bug, and even give you a hint about what the bug is. After you find and fix the bug, run the code again. Read the new error message and find the next bug, until the program runs fully! If you can't remember how to fix a certain line of code, look at one of your past projects for an example.
