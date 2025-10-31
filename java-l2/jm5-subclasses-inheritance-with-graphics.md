### OBJECT-ORIENTED PROGRAMMING WITH GRAPHICS

Today, we are going to apply our understanding of object-oriented programming to some graphics projects! If the student does not already have BlueJ installed from Java Level 1, download **BlueJ Version 3 including the JDK** from <https://www.bluej.org/versions.html>. (We have had issues running the projects in BlueJ Version 4.)

In BlueJ, we will create a separate Class file for each class we write, and then we will create an Applet file as our main driver to construct our objects and draw them.

### JM5 PROJECT 1: TRAIN CLASS

SOLUTION LINK :<https://static.junilearning.com/java2/jm5-train.java>

Explain to the student the project we will be working on today. You may want to annotate a simple sketch of the Train we are drawing and the special properties of the FirstTrain.

To set up a file for our Train class, click File -> New Class, and name the class Train. The student can either work with the template code as provided or delete all of the code and start from scratch.

1\. Create a Train class with private instance variables for the train's starting x and y coordinates (i.e. the top left coordinate its first car), color (this should be a `Color`object, not a string), and number of cars.

2\. Create a constructor that takes in all 4 parameters.

3\. When we create classes for graphics-related objects, we need to `import java.awt.*;` at the top. We also need to write a `draw()` method that takes in as a parameter `Graphics g` and returns `void`. Have the student write this method to draw a rectangle of correct color for each car of the train, with two black wheels below. They will need to work through the coordinate math!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM5 PROJECT 2: TRAINMAIN APPLET

SOLUTION LINK :<https://static.junilearning.com/java2/jm5-train-main.java>

Let's test out our Train class now! In BlueJ, click File -> New Applet, and name the applet TrainMain. You can delete all of the template code. At the top of our code, import `java.awt.*` and `java.applet.*`, both of which help with our graphics drawing.

Now, we can set up the main driver class and method where we will create our Train objects. Set up a public class `TrainMain` that extends `Applet`. Inside this class, its only method will be `paint()` which takes in as a parameter `Graphics g` and returns `void`. This is equivalent to our `main()` method in other programs.

Inside of `paint()`, create a Train class with parameters of your choosing. Then, call `draw()` on that object. Compile and run the applet by right clicking on the applet in the main BlueJ screen and selecting Run Applet. Debug the code as needed and create as many Trains as you would like to test! Keep in mind the boundaries of the canvas (the size of the window can be stretched after the applet runs).

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM5 PROJECT 3: FIRSTTRAIN SUBCLASS

SOLUTION LINK :<https://static.junilearning.com/java2/jm5-first-train.java>

1\. Create a FirstTrain class that is a subclass of the Train class. It should have additional private instance variables to determine whether this train car has a chimney and/or a window.

2\. Create a constructor for FirstTrain that takes in all of the instance variables needed. Remember, FirstTrains will always only have one car!

3\. Write the `draw()` method for FirstTrain. It should start by calling `super.draw(g)`which performs all of the drawing functions of Train. Then, it should draw a window and/or chimney as needed. Remember, what do we need to do in order to access the starting x and y coordinate of the Train superclass?

4\. Test out this subclass by adding FirstTrains to our TrainMain applet. The student should complete the project with at least three different Trains with FirstTrains being rendered, with varying properties!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
