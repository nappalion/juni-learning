### CONDITIONALS

**Conditional statements** are `if... else if... else` statements. Show the student an example, and explain how only one code path can be chosen.

The conditions inside conditional statements involve these operators: `==, !=, >, <, >=, and <=`. Make sure the student understands what these operators mean.

Multiple conditions can be combined with `!` (not), `&&` (and), and `||` (or). Try writing some examples with the student. Note that `&&` has precedence over `||`.

Note that for strings specifically, we do not use `str1 == str2` to compare strings. Instead, we use `str1.equals(str2)`.

### JS3 PROJECT 1: CODE YOUR OWN ADVENTURE

SOLUTION LINK :<https://repl.it/@JuniLearning/JS3-Code-Your-Own-Adventure?skipMigration=1>

Show the student the demo, and make sure to test what happens if one of the options is not properly selected. Then, have the student brainstorm a plot for their own Choose Your Own Adventure game.

In this project, discuss with the student conditionals can be nested, meaning we can place an `if-then` statement inside of another.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS3 PROJECT 2: COLOR MIXER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS3-Color-Mixer?skipMigration=1>

Prompt the user to enter two primary colors. Make sure that they enter either `red`, `yellow`, or `blue`! If they don't enter a valid color, print an error message and end the program. If both colors are valid, print the color you get when you mix them together!

Use the logical OR operator (`||`) to validate the user input. You will need to teach your student about the NOT operator (`!`) to do this properly.

Help your student use the logical AND operator (`&&`) to check for certain combinations of colors. Make sure to think about reverse cases (`red` and `blue` or `blue` and `red`), and cases when the colors are the same (`red`and `red`)!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### SUPPLEMENTAL GRAPHICS PROJECT: WHICH SHAPE?

SOLUTION LINK :<https://static.junilearning.com/java1/js3-which-shape.java>

Let's use conditionals to decide which shape to draw! Define a string called `shape` that stores either "circle," "square," "pacman," or another shape of your choosing. Have the computer draw the shape that `shape` is set to.

In Java, to check whether two strings are equal to each other, we have to use `string1.equals(string2)`. Show the student how to do this.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

**Note:** This project requires using BlueJ. This is an optional project, feel free to skip this project if your student is not interested in graphics or is not able to install BlueJ.

WARMUP

### JS3 SUPPLEMENTAL PROJECT 1: ELEVATOR LIMITS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS3-Elevator-Limits?skipMigration=1>

The Royal Hotel has hired you to create a warning system for their elevator, which can hold up to 1,500 pounds. Have the user type in how much the elevator weighs. If the elevator is above the weight limit, warn the people on the elevator by telling them how many pounds overweight the elevator is. Otherwise, tell the people how much under the weight limit the elevator is.

MEDIUM

### JS3 SUPPLEMENTAL PROJECT 2: WEATHER ACTIVITIES

SOLUTION LINK :<https://repl.it/@JuniLearning/JS3-Weather-Activities?skipMigration=1>

Write a program that asks the user what the weather is today. Based on their answer, print out an activity to do given the weather. For example, if the user says "sunny" then the program might print "Go to the beach!" If the user types in a weather condition the program does not know about, make sure to print something out as well.

MEDIUM

### JS3 SUPPLEMENTAL PROJECT 3: TOO CHICKEN TO CROSS THE ROAD

SOLUTION LINK :<https://repl.it/@JuniLearning/JS3-Too-Chicken-to-Cross-the-Road?skipMigration=1>

Charlie the chicken is too chicken to cross the road! Help him by asking the user to input whether the left side of the road is clear, and then whether the right side of the road is clear. If both sides are clear, tell Charlie it is safe to cross. Otherwise, tell him which side there are cars on (left, right, or both). Note that we can read in a user-inputted boolean with `s.nextBoolean()`.

CHALLENGING

### JS3 SUPPLEMENTAL PROJECT 4: SPREADSHEET WIDTH

SOLUTION LINK :<https://repl.it/@JuniLearning/JS3-Spreadsheet-Width?skipMigration=1>

Write a program that correctly prints out how a word would look in a spreadsheet cell with a given width. First, have the user input both the number of characters wide the spreadsheet cell is, and the word. Then, determine whether the word will fit, and either pad or cut off the word accordingly. For example, if the string is "conditionals" and the width is 5, then the final string will be `|condi|` with the left and right "|" representing the edges of the spreadsheet. Or, if the string is "hi" and the width is 5, then the final string will be `|hi   |`. Make sure to add "|" to the start and end of the final string!

**Instructor Note**: You may want to come back to this project after the student has learned about loops!
