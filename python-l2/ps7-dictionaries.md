### DICTIONARIES

A **dictionary** is another data type in Python. Dictionaries consist of **key-value** pairs. Show the student an example of a dictionary, where the keys are grocery items (strings) and the values are their prices (integers), e.g. `prices = {"soap": 2, "apple": 1, "frozen_pizza": 5}`. If we didn't have dictionaries, how would we keep track of this data? Why would it be hard to maintain two parallel lists?

How do we look up an item's price in this dictionary? Show the student how to access a value with `dictionary[key]`. Note that this is similar to how we index into a list.

How do we check if an item exists in this dictionary? Show the student how to use `if key in dictionary:...`.

How do we iterate through the dictionary? Show the student how to use `for key in dictionary:...`.

Make sure the student understands that keys and values can take on any data type in a dictionary. For example, create a dictionary where the keys are integers and the values are lists.

### PS7 PROJECT 1: DICTIONARIES PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Dictionaries-Practice?skipMigration=1>

**Instructor Note**: Have your student describe each section of their code, for practice with commenting.

Create a dictionary where there are five key-value pairs. Each key should be a word in English language and each value should be the word's definition. Then, print out the dictionary.

Create a dictionary where the keys are the numbers 1 to 25 and the values are their squares. Then, print out the dictionary.

Create a dictionary where the keys are the numbers 1 to 25 and the values are their factorials. Then, print out the dictionary. Try to write your factorial function from the other day from scratch!

Challenge: Ask the user for a word. Create a dictionary where the keys are the letters in the word and the values are the number of times each letter appears in the word. Then, print out the dictionary.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS7 PROJECT 2: SONG GENERATOR 2

PROJECT LINK:<https://repl.it/@JuniLearning/PS7-Song-Generator-2-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Song-Generator-2?skipMigration=1>

Show the student the demo. What's the main feature that's been upgraded in this Song Generator?

The student should observe that we can type in a duration for each note, like whole, half, quarter, or eighth. They should understand how to use a dictionary to translate this duration to a number.

The student may program in as many different possible values for the duration as desired!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS7 SUPPLEMENTAL PROJECT 1: BIRTHDAY CONVERTER

PROJECT LINK:<https://repl.it/@JuniLearning/PS7-Birthday-Converter-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Birthday-Converter?skipMigration=1>

Ask the user to enter their birthday in the form mm/dd/yyyy. Your program should print out their full birthday - for example, 01/01/1995 would convert to January 1st, 1995. The starter code provides two dictionaries: `monthToString`, which maps month numbers to their name, and `daySuffix`, which maps the last digit of day numbers to their corresponding suffix (i.e. "th," "st," or "nd"). However, note that there are exceptions for the 11th, 12th, and 13th of the month that you will need to account for!

CHALLENGING

### PS7 SUPPLEMENTAL PROJECT 2: TEST SCORES

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Test-Scores?skipMigration=1>

Your AP Computer Science A teacher would like to be able to store each of her student's test scores and average them. Write a program that firsts asks for the number of students and the number of tests they each took. Then, ask the user to enter in the test scores, storing each score in dictionary where the keys are the names of the students and the values are their lists of test scores. Print out both this dictionary and another dictionary that maps each student with their average test score.

**Instructor note**: You may need to show your student how to initialize each value of a dictionary to an empty list.

WARMUP

### PS7 SUPPLEMENTAL PROJECT 3: COFFEE SHOP

PROJECT LINK:<https://repl.it/@JuniLearning/PS7-Coffee-Shop-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Coffee-Shop?skipMigration=1>

A coffee shop keeps an electronic record of the prices of their coffee drinks. Currently, they store the drink and the price in "parallel lists," meaning the first list contains all the drink names, and the second list contains their corresponding prices. They just learned about dictionaries, and they think this would be a smarter way of storing the prices. Convert their parallel lists into a dictionary without retyping the items, and then print out their entire menu (i.e. how much each drink costs).

CHALLENGING

### PS7 SUPPLEMENTAL PROJECT 4: DICTIONARY INDEXING

PROJECT LINK:<https://repl.it/@JuniLearning/PS7-Dictionary-Indexing-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Dictionary-Indexing?skipMigration=1>

Use your knowledge of indexing into lists, tuples, and dictionaries to figure out how to print the numbers "one" through "eight" with the given dictionary `d`in the starter file.

MEDIUM

### PS7 SUPPLEMENTAL PROJECT 5: DEBUGGING DICTIONARIES

PROJECT LINK:<https://repl.it/@JuniLearning/PS7-Debugging-Dictionaries?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/PS7-Debugging-Dictionaries-Solution?skipMigration=1>

Your friend, Kant D. Bugg, is learning how to use dictionaries. Kant wants to use a dictionary to keep track of all his Halloween candy - he has several different types of candy, and wants to keep a count of each type. Unfortunately, his script has some bugs in it. Help Kant find the bugs and get his script running!

Each time you run the code, read the error messages in the console. Each message will tell you which line to look for a bug, and even give you a hint about what the bug is. After you find and fix the bug, run the code again. Read the new error message and find the next bug, until the program runs fully! If you can't remember how to fix a certain line of code, look at one of your past projects for an example.
