### CHECK-IN #1: VARIABLES

**Variables-1,2**: What is a variable? Store the string "animal" in a variable called word. Store the number 42 in a variable called num.

**Variables-3**: Print one of the variables. What exactly will print to the console?

- **Things to look for**: Do they understand that what's stored inside of the variable is being printed?

**Variables-4,5**: What type of data is stored in `num`? Can you turn it into a string?

- Note: If the student simply adds quotes, ask them to also do it without using quotes.

**Variables-6**: Ask the user to guess an animal, and then to guess the color of that animal.

- **Things to look for**: Does the student store the input in a variable without being prompted? Does the student make a different variable for each input (and name them appropriately)?

**Variables-7**: Print the number of letters in the animal the user guessed (so that it works no matter what animal the user chose!)

- **Things to look for**: Does the student know how to use len() on a variable? Do they understand that this returns the number of letters in the string?

**Variables-8**: Print only the third letter in the color that the user guessed.

- **Things to look for**: Does the student understand that the index starts at 0?

**Variables-9**: Print a statement that tells the user what animal and color they guessed (make sure there's a space between the color and animal!)

### CHECK-IN #1: LOOPS

**Loops-1**: What is a loop? What do we use it for?

**Loops-2**: What is the difference between a for loop and a while loop?

- **Guiding question**: If the student doesn't know, ask "Do you remember in what cases we usually use each?"

**Loops-3**: Print the numbers 0-10 using a for loop.

- **Things to look for**: If they understand that the loop starts at 0 and goes up to but not including number in `range(x)`.

**Loops-4**: Print each individual letter of the color from the user input above, using a for loop.

- **Things to look for**: Do they understand how to index a string and that the index of increases with the for loop? Do they understand that first letter in string is index 0?
- **Guiding question**: A common error is that the student will write `print(i)` instead of `print(color[i])`. Have them run this, ask them what did print to screen (numbers), and what they wanted to print to screen(letters). Ask "how do you access the specific letter in the string?"

**Loops-5**: Print every third number from 6 to 15 using a for loop.

- **Guiding question**: If student doesn't know on their own, you can ask "what 3 things do we need to tell the loop?" (i.e. where to start, where to stop, and what to increment by).

**Loops-6**: Using a while loop, print the numbers 0 to 15.

- **Things to look for**: Can the student write while loop syntax with `while [condition]:`? Do they know how to initiate the value before the while loop and increment the value in the loop?
- **Guiding question** (if the student forgets to increment or initialize): "What's different about writing a while loop vs a for loop? What do we need to make sure to add in/where does each piece go?"

**Loops-7**: Using a while loop, print every other letter of the animal that the user inputted, starting from the second letter.

- **Things to look for**: Does the student know how to initiate the value before the while loop and increment with different values? Do they understand that increasing i in the loop changes the letter of the string that is being accessed?
- **Guiding question**: Like the for loop problem above, if they use `print(i)` instead, ask how we reference the specific letters from the animal variable

**Loops-8 (bonus question)**: Print the numbers 1 to 10 using a `while True` loop

- **Instructor Note**: Students have only been briefly introduced to `while True` loops thus far, and so it is completely fine if they don't know how. This is simply a bonus question to review `while True`loops, and segue into conditionals. If they don't remember how to do it, it's okay to save this for homework and move on.

### CHECK-IN: #1 CONDITIONALS

**Conditionals-1**: What is a conditional statement? Can you think of an example of a conditional in real life?

**Conditionals-2**: Using the guesses that we asked the user for above, we want to check if the user guessed correctly! First things first, let's just check if they guessed a cat. If the animal they guessed was a cat, tell the user "we love cats!"

- **Things to look for**: Note that this can also inform the strings & variables questions 2,4,6 above, namely if student understands that the variable holds a string. Also check whether the student understands the difference between `==`and `=`, and review it if not.

**Conditionals-3,4,5,6**: Next, let's tell the user whether they got the right answer of a black dog! Print "Correct answer!" if the animal is a black dog, print "Almost there!" if the animal is either black or a dog, and print "Incorrect answer :( " if the user guessed neither.

- **Note**: This also serves to check understanding of variables, namely what each of the two variables holds
- **Things to look for**: Check if student knows that (and why) they don't need to put a condition after the else statement

**Conditionals-7**: Do you remember what a nested if statement is? How would you change part of the above problem to include a nested if statement?

- **Note**: The student does not have to rewrite the whole thing as long as they write one nested if statement

### CHECK-IN #1: ADDITIONAL ADVANCED PROJECTS

**Instructor Note**: This is an optional practice project provided to the instructor in case you need extra material during the check-in, or would like something to assign for homework. You can also assign a supplemental project from one of the modules covered in this review session.

**Letter Shifter**: Ask the user for a word. If the word has an even number of letters, shift all the letters up one to the next letter in the alphabet. If the word has an odd number of letters, shift all the letters back one to the previous letter in the alphabet.

- This can be completed at the end of the assessment or assigned for homework.

**Letter Shifter Variant**: Ask the user for a word. For all even-numbered letters (e.g. index 0,2,4) in the word, shift the letter up one, and for all the odd-numbered letters (e.g. index 1,3) in the word, shift the letter down one.

- This can be completed at the end of the assessment or assigned for homework.
