### LISTS

Earlier, we learned about strings, which are a way to put single letters and symbols together and store them in variables. What if we wanted to store a whole bunch of different numbers or words together at once? We can store those kinds of things in another type of variable, called a **list**.

In real life, what might you put into a list? For example: groceries, your favorite sports, places you've lived, the names of your family members.

In programming, we put items into lists so that we can conveniently look through them in our programs!

Create a new Scratch project. Using [this project](https://scratch.mit.edu/projects/309284676) as a rough guide, show your student how to create a list, add elements to a list, get the length of a list, and delete of all a list.

### GM7 PROJECT 1: BUCKET LIST

PROJECT LINK:<https://scratch.mit.edu/projects/308826506/>

SOLUTION LINK :<https://scratch.mit.edu/projects/308824008/>

Have you ever heard of a "bucket list"? It's a list of things you want to do in life some day! Let's make a program that stores those things in a list, and then repeats it back to us.

1\. When the green flag is clicked, have the cat ask, "Tell me 5 things on your bucket list!"

2\. Program the cat to repeat this five times, adding the user's response to the list each time.

3\. Now that the list is complete, have the cat loop through the list and repeat each bucket list item back to us. **Instructor Note**: Have your student start by using `say item 1 of Bucket List`, `say item 2 of Bucket List`, and so on, and then point out that we could make a variable that keeps track of the list item that we're on (just like we did with the Spelling Bee project!).

Challenge: Change the code so that instead of asking for five items, the cat will keep asking for new things to put on the list until the user types "stop."

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GM7 PROJECT 2: LIST PRACTICE

PROJECT LINK:<https://scratch.mit.edu/projects/315090026/>

SOLUTION LINK :<https://scratch.mit.edu/projects/315051160/>

1\. When the spacebar is pressed, make the cat ask, "What number do you want to add to the list?" Add the number the user enters to the list.

2\. When the green flag is clicked, delete everything in the list.

3\. When the 1 key is pressed, program the cat to read the list normally, saying each number in the list for 1 second.

4\. When the 2 key is pressed, program the cat to read each number in the list doubled.

5\. When the 3 key is pressed, program the cat to read the list backwards.

6\. When the 4 key is pressed, program the cat to read each number and then whether the number is odd or even (e.g.: "1, Odd, 14, Even,...").

**Instructor Note**: If your student would benefit from further practice, some other exercises include (feel free to make up your own as well):

- Say every other number in the list
- Say every number in the list, multiplied by 10
- Say each number and then turn that many degrees to the right

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GM7 PROJECT 3: MUSIC MEMORY

PROJECT LINK:<https://scratch.mit.edu/projects/309658040/>

SOLUTION LINK :<https://scratch.mit.edu/projects/309653930/>

How good is your memory? The keyboard will play a series of notes, and you have to repeat them back correctly!

1\. Make the keyboard introduce the game and say "Ready... Set... Go!"

2\. Program the keyboard to say and play 3 random notes, adding these notes to a "solution" list.

3\. Ask the user to type in their note guesses, one note at a time, adding these notes to a "guess" list.

4\. If an incorrect note is typed in, game over!

5\. If the user types in all the correct notes, make the game start over with the keyboard playing one more note than last time.

**Instructor Note**: As an extension, the student can make the keyboard say what the correct notes were, if the guess was incorrect. They can also change the game so the user gets to decide how many notes they need to try to memorize.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GM7 SUPPLEMENTAL PROJECT 1: MULTIPLE MAGIC

PROJECT LINK:<https://scratch.mit.edu/projects/337820507>

SOLUTION LINK :<https://scratch.mit.edu/projects/337817856>

Build a game for yourself to test how quickly you can calculate multiples of a number!

1\. When the green flag is pressed, create a variable and set it to a random number between 1 and 10. This will be the number we want multiples of.

2\. Make a list to keep track of which multiples the player has entered, and a variable to keep track of their score.

3\. Have the wizard introduce the game and then start asking for multiples of your number continuously.

4\. Check if their answer is a multiple of that number, and also check if this multiple has already been entered. Play a noise, update the score, and update the list accordingly, depending on whether their guess counts toward their score.

5\. It would be more challenging if this game were timed! Create a timer variable and give the user 30 seconds to play the game.

CHALLENGING

### GM7 SUPPLEMENTAL PROJECT 2: WHEEL OF FORTUNE

PROJECT LINK:<https://scratch.mit.edu/projects/340691786>

SOLUTION LINK :<https://scratch.mit.edu/projects/342643080>

Welcome to the Wheel of Fortune! In this game, the user has a certain number of guesses to guess every letter of the secret word.

1\. Construct a word bank using a list, from which the computer will choose a random word of at the beginning of each game.

2\. Once the secret word is decided, add all the letters of the word to a new list and count the total number of unique letters in the word. Use this variable to keep track of the total number of letters the user needs to guess correctly. As you are adding the letters, make sure you don't add the same letter twice.

3\. Ask the user to guess a letter. If they guess a letter that is in the secret word (and they have not already guessed this letter), add this letter to the guess list and and update the variable you are using to keep track of how many correct guesses the user has made.

4\. Allow the user a certain number of guesses to win the game (for example, the length of the word, plus 5).

5\. The user wins the game if they have correctly guessed all of the letters in the word, and they lose if they run out of guesses!
