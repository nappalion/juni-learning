### CHECK-IN #2: FUNCTIONS

**Functions-1**: What is a function? Can you give me an example of a built-in function in Python?

**Functions-2,3**: Define a function that takes in two numbers, and returns the product of those two numbers.

- **Things to look for:** Did the student include two variables as inputs? Did they properly define the `return` line?

**Functions-4,5**: Using the function you wrote above, print the product of 15 and 22.

- **Things to look for:** Does the student understand the difference between defining a function and calling a function? (Note: If they try to add code inside of the function definition to print the answer, they have not yet mastered this concept.)

**Functions-ALL**: Let's play a game! 1. Make a variable that is randomly set to either 0 or 1 (this tracks whether the player wins or not). Make another variable that contains a random number from 1 to 1000 (this is how much money the player wins). Now let's play the lottery! 2. Define a function that takes in the two random variables we created. The function should return a string that either tells the player that they lost, or tells the player how much money they won. 3. Print a message that welcomes the user to the lottery, and then calls the function to play the game.

- **Things to look for:** Does the student know that certain Python modules (`random`) have to be imported and how to use the `random.randint()` function? Are they able to understand that the function is taking in two variables?
- **Note:** If the student is confused about how the random numbers work in the lottery function, have them print the two variables before calling the function.

### CHECK-IN #2: LISTS

**Lists-1**: What is a list?

**Lists-2**: Create an empty list called `guests`.

**Lists-3**: Let's make a guest list for a birthday party! Add 3 friends you'd like to invite to your empty list, without typing directly in our original code to create our list.

**Lists-3a**: Oh no! We have too many guests. Uninvite one guest by taking them out of the guest list. Then, print out our finalized guest list so we know who's coming!

**Lists-4**: Now, print only the first name in the list.

**Lists-5**: To make a finalized guest list, print out "My guest list: " and then each name on the list in a separate line below.

- **Instructor Note:** Give the student a hint to use a for loop if they do not do so initially.

**Lists-6**: Let's try this out with some numbers: using a loop, add the numbers 1 to 20 to a list called `nums`. Print the list.

- **Things to look for:** Does the student know to create an empty list outside of the loop? Are they able to append within the loop?

**Lists-6a**: Now, add only the even numbers between 1 and 20 to a list called `evens`. Print the list.

- **Things to look for:** Does the student create a separate empty list before the loop? Do they understand where in the loop to add to the list? (Also reviews conditionals, indexing, and using mod.)

### CHECK-IN #2: DICTIONARIES

**Dictionaries-1**: What is a dictionary? Why are dictionaries useful?

**Dictionaries-2**: Create a dictionary with 3 of your favorite athletes and their corresponding jersey numbers.

- **Instructor note:** This is an example; feel free to tailor to students interests, e.g. family members and their ages, movies and the year they were released.

**Dictionaries-3**: Look up and print out the number of one of the players in your dictionary.

**Dictionaries-4**: On a new line, add one more player to the dictionary, without typing directly in our original code to create the dictionary.

**Dictionaries-5**: For all the players in your dictionary, print only the player names. Then, print only the player numbers.

- **Things to look for**: Does the student understand the difference between the key and the value, and how to access each?

**Dictionaries-6**: Let's make sure you added my favorite basketball player to the dictionary. Check if Steph Curry is in the dictionary, and print a message if he is.

**Dictionaries-6,4**: Now, add to the above code so that if Steph is NOT already in the dictionary, it prints a different message and adds him to the dictionary. Print the new dictionary.

- **Things to look for**: Double-check if the student really understands how to add to a dictionary; reviews conditionals.

**Dictionaries-7**: Create a dictionary with 15 key-value pairs, where the keys are a random number between 0 and 1000, and the values are the number of digits that the key contains.

- **Things to look for**: Does the student understand that in this case, the value is being determined by the key, and how to define each within the for loop?
- Change the number of keys and discuss how the possible values (digits) will change, and why some values appear more often than others.

### CHECK-IN #2: SETS

**Sets-1**: What is a set? What qualities does it have?

**Sets-2**: Create an empty set called `recipe`.

**Sets-3**: Add at least 3 ingredients to the set that you'll need for your recipe.

**Sets-3a**: Oops! You realized you already had one of the ingredients at home. Remove one item from the set. Print the final set.

**Sets-4**: Create another set called `recipe2` and add your ingredients there (you can type directly in the set). Now let's get our final grocery list. Create a set called `ingredients` that contains all of the ingredients in either set. Print the new set.

**Sets-5**: We'll want to buy more of the ingredients that the two recipes have in common. Print out the ingredients that appear in both sets.

**Sets-6**: We're at the grocery store, and want to check if garlic was one of our ingredients we need to buy. Print a message to the user to tell them whether garlic is in both sets, one of the sets, or neither. (Note: Try to do this using conditionals, but try *not* to use `and` or `or`!)

**Sets-7**: Save one of our ingredients, "banana", in a variable. Add all the letters in the variable into a set. In the case of "banana", what do you think the set will contain?

**General Comprehension**: In a recipe, why might we want to use a set for ingredients, but a list for the cooking instructions? Can you think of a way a dictionary could be useful when making a recipe?

- **Example Answer**: 1. In a case where we just want the full list of all ingredients used, and we don't care if it was used in more than one food. 2. Cooking instructions need to be in order - or else we'd have a mess! 3. It could hold an ingredient, and its corresponding quantity/measurement.

### CHECK-IN #2: ADDITIONAL ADVANCED PROJECTS

**Instructor Note**: This is an optional practice project provided to the instructor in case you need extra material during the check-in, or would like something to assign for homework. You can also assign a supplemental project from one of the modules covered in this review session.

**Sets Practice Project**: Ask the user to write a sentence. Print the set of unique letters used in the sentence, and tell the user the number of different letters contained in the sentence.

**List and Sets**: Let's see how big of a vocabulary our favorite authors (or lyricists) have! Ask the user to copy in a paragraph from their favorite book (or other piece of writing). Create a set of all the unique words, and print a message telling the user the number of different words contained in the paragraph out of the total number of words.

- **Instructor Note**: You will need to show your student how to use `split()` to split the paragraph into a list of words.
