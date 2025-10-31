### CASTING 

**Reference Code**: <https://replit.com/@JuniLearning/JS1-Casting-Reference>

- Have the student create a **Custom Project** (a blank project) to store their reference code for the topics you are about to introduce.

**Casting** tells the computer to treat a variable as a different type.

- Have the student think of an example of when the variable type would need to change. One example might be rounding a double.

Sometimes, the computer performs casting automatically. For example, when we add an integer and a double together, it will result in a double, because the computer automatically casts the integer to a double before adding.

- Have the student create an integer `one` and a double `half` and sum the two variables to create a variable `double onePointFive`. Then, print out the value of `onePointFive`.

In most cases, however, we need to explicitly specify the new type. We cast a variable by specifying the new type the variable should be considered as in parentheses before the name of the variable.

- Let's try casting `onePointFive` to an integer. Have the student print out `(int) onePointFive`. What happens? When we cast a double to an integer, it always rounds down to the nearest integer.
- Have the student cast `one` to a double. What happens?

Note that as with normal order of operations, parentheses take precedence, so `(int) num / otherNum` will not always produce the same result as `(int) (num/otherNum)`. Have the student experiment with their code to understand what results in these cases:

- When two integers are divided
- When a double is divided by an integer
- When two integers are divided and then cast to a double

Forcing the computer to treat a variable differently can result in a loss of information.

- Have the student try running `int newNumber = half`. Why is there an error?

### MATHEMATICAL OPERATORS

**Reference Code**: <https://replit.com/@JuniLearning/JS2-Math-Operators-Reference#Main.java>

- Have the student create a **Custom Project** (a blank project) to store their reference code for the topics you are about to introduce.

**Arithmetic operators** allow us to perform operations like addition, subtraction, multiplication, and division on numbers. Expressions are read from left to right with traditional order of operations.

- Remind the student that parentheses take precedence by having them print the value of `5 + (6 / 3)`
- Have the student print `5 + 6 / 3` to remind them that `*`, `/`, and `%` have precedence over `+` and `-`
- Have the student evaluate `5 * 6 + 7 / 9 + 3 - 2` on paper, and then validate their guess by printing the answer.

**%**: This is called the modulus operator, or **mod**. It returns the remainder when two numbers are divided.

- Have the student print  `5 % 3` and `4 % 2`.

**=** : The single equals sign is the **assignment operator**. As we have seen, this means that the expression on the left hand side of the equals will be set to the right hand side after evaluation.

### JS2 PROJECT 1: TEMPERATURE CONVERTER

SOLUTION LINK :<https://replit.com/@JuniLearning/JS2-Temperature-Converter#src/main/java/Main.java>

Starting with converting from Fahrenheit to degrees Celsius, what information do we need from the user?

- Show the student how to save the input as an integer using the line `int tempFahrenheit = scanner.nextInt()` if they haven't learned `nextInt()` already.

Have the student use math operators to convert to degrees Celsius then print the result.

- Checking the result against an [online conversion calculator](https://www.calculatorsoup.com/calculators/conversions/fahrenheit-to-celsius.php), what do they notice about the result?
- Guide the student towards noticing that since our result is an integer, it always rounds down, resulting in a less accurate answer.

How can we get a more accurate conversion? The student should use casting to convert `tempFahrenheit` to a double.

- Now let's say we want to round our answer to the nearest degree. We can cast the answer back to an `integer` to do so.

Finally the student should perform the operations in reverse to convert from Celsius to Fahrenheit.

**Instructor Note:** Don't use the methods from `java.lang.Math` in the solution! Only casting should be used.

- You can also show the student how to use `nextDouble()` to store the input as a double.

### SESSION RECAP & ASSIGNMENT

Always aim to assign 30-60 minutes of homework (err toward 60 minutes unless otherwise discussed with Juni HQ), and **record the assignment in detail in the session notes right after class**. The assignment should contain a mix of:

- finishing **specific steps from project(s)** in class today
- completing **specific Supplemental Projects**
- watching **specific Juni videos** as review for today's material or as a preview for next class's material
- using the **Recording Studio to explain how they programmed a specific project** (make sure the student knows how to use the Record button at the bottom right corner of the project) - truly completing a project means the student has a complete understanding of how they programmed it, and is able to communicate about their work!\
  We recommend that using the Recording Studio is always included as part of the homework, as we want to help Juni students practice these communication skills, in addition to everything else they are learning with you. Before you end class, please **make sure the student is 100% clear on how to access all aspects of their assignment**!

What did we learn today? Any questions?

### IMPORTANT NOTE

The projects below are optional projects using BlueJ to introduce graphics. We recommend these projects for students who are interested in learning graphics! Feel free to skip these projects if your student is not able to download Blue J.

### SETTING UP AN APPLET (OPTIONAL)

For our graphics-related Java projects, we are going to use an application called BlueJ to write our code instead of the Juni Learner Portal. We recommend downloading **BlueJ Version 3 including the JDK** from <https://www.bluej.org/versions.html>, as we have had issues running the projects in BlueJ Version 4. **Please pay special attention to the BlueJ version!**

Have the student download the right version of BlueJ and open the application. Note that there are reference instructions and images provided if they open the first BlueJ project in their Learner Portal, JS2 Project 1: Basic Shapes.

Now, we will need to create a new project to hold all of our files. After creating a project, right click in BlueJ and select New Class. Name the class with a capital letter to start and camel casing (e.g. BasicShapes). This is how classes must be named in Java.

We need a bit of template code to set up our Java projects. First, you can clear all of the starter code in the file. Then, you can either have the student copy and paste in from this [template code file](https://static.junilearning.com/java1/starter.java) or have them type it in while lightly explaining the different pieces.

Note that the class name in the header (which just says `ClassName` in the starter file) must match the class name that the project was created with.

When a file is ready to be run, click Compile first. Then, in the window that shows all of the applets in rectangles, right click on the applet and select Run Applet. The following window will allow you to select the dimensions (they can be left as 500x500) and then click Ok to see the results!

### BASIC SHAPES (OPTIONAL)

SOLUTION LINK :<https://static.junilearning.com/java1/js2-basic-shapes.java>

Show the student the `g.fillRect()` method, which takes in x, y, width, and height as inputs. Have the student experiment with different numbers to understand how the coordinate system works.

Show the student how to set the color with `g.setColor(Color.red)`. The full list of colors is [here](https://docs.oracle.com/javase/7/docs/api/java/awt/Color.html).

Show the student the `g.fillOval()` method, which takes in x, y, width, and height as inputs. Have the student code a different color/size oval.

Show the student the `g.fillArc()` method, which takes in x, y, width, height, startAngle, arcAngle. Have the student experiment with different numbers to understand how the startAngle and arcAngle work.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### HAPPY GRAPHICS (OPTIONAL) 

SOLUTION LINK :<https://static.junilearning.com/java1/js2-happy-graphics.java>

Use the methods we learned today to program a smiley face drawing with two eyes and a mouth! Add any other facial features you would like.

Also, use the methods we learned today to program two Pac Men facing each other!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS2 SUPPLEMENTAL PROJECT 1: RAINBOW

SOLUTION LINK :<https://repl.it/@JuniLearning/JS2-Rainbow?skipMigration=1>

Use the methods you have learned to create a rainbow! Make sure there are six colors in your rainbow: red, orange, yellow, green, blue, and magenta.

MEDIUM

### JS2 SUPPLEMENTAL PROJECT 2: SNOWMAN

SOLUTION LINK :<https://repl.it/@JuniLearning/JS2-Snowman?skipMigration=1>

Use the methods you have learned to create a snowman! Customize it however you like - you can add a hat, a scarf, a face, arms, and/or snowflakes.
