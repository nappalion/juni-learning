### Getting user input

So far, we've been using event listeners to have the sprites react in the way we want them to when a certain button is pressed. What if we wanted them to do something based on what we type in?

Open a new Scratch project. Using [this project](https://scratch.mit.edu/projects/294405966/editor/) as a rough guide, introduce the `ask ___ and wait` and `answer` blocks. It's important that the student understands the `answer` block contains what the user typed in.

Sometimes, we want to check if something is equal to something else. For example, we might want to see if our answer is equal to a certain number. Introduce the `___ = ___` block. Make the sprite ask for a number between 1 and 5. If the correct number is typed in, then say "You guessed it!"

Other times, we want to check if something is less than or greater than something else. Introduce the `___ < ___` and `___ > ___` blocks. You may have to explain these symbols to the student. Make the sprite ask for a number greater than 10. If the number is greater than 10, then say that it's greater. Else, say that it's smaller.

### GS7 Project 1: Math Facts

Project link:<https://scratch.mit.edu/projects/295332936/>

Solution Link :<https://scratch.mit.edu/projects/294539961/>

1\. When 1 is pressed, have Gobo ask a question like "What's 9-7?" Based on how the user answers, Gobo should change his costume, make a sound, and/or say something to indicate a correct or incorrect answer.

2\. When 2 is pressed, have Gobo ask a question like "What's a number less than 0?" Based on how the user answers, Gobo should change his costume, make a sound, and/or say something to indicate a correct or incorrect answer.

3\. When 3 is pressed, have Gobo ask a harder math question that allows the user to keep answering until the answer is correct. Gobo should indicate each time whether the answer was correct, or if the answer should be higher or lower. **Instructor Note**: Be sure to emphasize the fact that the sprite needs to "ask" forever until the user answers correctly, so the forever block needs to go around everything. Also, once your student puts in the condition to check if the number is too low or too high, point out that we had to put a condition inside of another condition. This is called a "nested conditional," and it's an important way that we can check to see if more than one thing is true at the same time.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS7 Project 2: Fortune Teller

Project link:<https://scratch.mit.edu/projects/297744913/>

Solution Link :<https://scratch.mit.edu/projects/297735619/>

Let's make a fortune telling hat! We'll program the hat so that it says a different fortune based on the number you type in.

1\. When the hat is clicked, make it ask the user for a number between 1 and 5.

2\. After the user answers, have that hat make a sound and spin in a circle twice.

3\. Depending on which number the user typed in, have the hat say a unique fortune!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS7 Project 3: Number Guesser

Project link:<https://scratch.mit.edu/projects/357452242/>

Solution Link :<https://scratch.mit.edu/projects/357452345/>

Let's make a game! Tara will think of a number between 1 and 100, and you have to guess what it is. If your number is too high or too low, Tara will tell you so. You win when you guess the right number!

When the green flag is clicked, have Tara ask you to guess what her number is. If you guess correctly, the game should celebrate that you won! If you guess incorrectly, the game should tell you "Too low" or "Too high" and ask you to continue guessing until you guess correctly.

Challenge #1: Once the user guesses correctly, also report the number of guesses it took to get the correct number!

Challenge #2: For extra practice, make another version of this game where the user has to guess a letter instead of a number.

**Instructor Note**: Because we have not formally covered variables in this course yet, the starter project provides the code that sets the `Random Number` variable to a random number. Simply explain to the student for now that similar to how the `answer` block has the value of what the user inputted inside of it, the `Random Number` block has the value of a random number inside of it when we start the project.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS7 Supplemental Project 1: Animal Crossing

Project link:<https://scratch.mit.edu/projects/328309551/>

Solution Link :<https://scratch.mit.edu/projects/328310531/>

1\. Pick a random backdrop (note that the backdrops are already named 1, 2, and 3 for you).

2\. Ask the user which animal belongs in that environment.

3\. Check to see which animal the user entered, and switch the costume to that animal. If we don't have that animal as an option, say "Sorry, that animal can't live here!"

4\. Wait for two seconds and switch to a random backdrop.

5\. Repeat steps 2-5 so the user can play forever!

**Instructor Note**: If the student wants to ensure the animal matches with the correct backdrop, see the advanced solution next to the original solution. You may have to explain to the student how to nest if statements inside of each other.

Medium

### GS7 Supplemental Project 2: Space Cadets

Project link:<https://scratch.mit.edu/projects/328310783/>

Solution Link :<https://scratch.mit.edu/projects/328308418/>

1\. When the green flag is clicked, make Spot go to Earth, Star, or Saturn randomly (note that these three sprites are already named 1, 2, and 3 for you).

2\. When the green flag is clicked, make Dot start at (0,0) and ask the user "Where is Spot?"

3\. Move Dot to the sprite that the user entered. If their input was invalid, say "Oops, we don't know that place!"

4\. Set up Spot so that he says "Hi Dot!" if he is touching Dot.
