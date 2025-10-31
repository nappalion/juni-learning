### CLICK HANDLERS IN JAVA

Today, we are going to learn how to make applets that respond to when the mouse is clicked! The big idea is that we are going to set up a `mouseClicked()`method that gets called every time the mouse is clicked when the applet is running. In this method, we are usually going to make some changes to some global variables and then call `repaint()`. This will trigger the `paint()` method to run, which re-renders the entire canvas.

Create a new applet in BlueJ (for the next project). You can clear all of the starter code in the applet file. Then, you can either have the student copy and paste in from this [template code file](https://static.junilearning.com/java2/jm7-click-handler-starter.java) or have them type it in while lightly explaining the different pieces.

Notice that there are other similar methods to `mouseClicked()`, which have to exist in the class because we are implementing the `MouseListener` class. We will try out these other methods later.

### JM7 PROJECT 1: CLICK CIRCLE

SOLUTION LINK :<https://static.junilearning.com/java2/jm7-click-circle.java>

Have the student create two global integer variables, x and y, to store the positioning of the circle. As you can see, the `mouseClicked()` method takes in a `MouseEvent`object. On this object, we can call `getX()` and `getY()` and store the results in our global variable. Then, we call `repaint()` to re-render the canvas.

Have the student define the `paint()` method to draw a circle with height and width 50, positioned at x and y.

Compile the code and try running the applet. See if a circle appears when the mouse is clicked (if not, debug).

Now, have the student edit `paint()` to make the circle always have a random size and color.

Notice that the circle isn't appearing precisely where we clicked. Why is that? The x and y coordinates that `fillOval()` takes in are used as the top left corner of the square that the circle is inscribed in, not the center of the circle. If we want the center of circle to be drawn where the mouse was clicked, then we have to do some math. See if the student can figure out how to modify the code accordingly.

Now, the student can try cutting and pasting the code in `mouseClicked()` into the other similar methods to experiment and understand what events these others methods respond to.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM7 PROJECT 2: BUBBLE MAKER

SOLUTION LINK :<https://static.junilearning.com/java2/jm7-bubble-maker.java>

Now, we are going to extend our Circle Maker so that the program can display 10 random circles at a time instead of 1. Since we have to re-render the canvas every time the mouse is clicked, how do you think we should save the data that we need to paint all 10 circles? What data do we need to save? We should save the x and y coordinates, the sizes, and the `Colors` in arrays!

Start by focusing on the x and y positions. Replace our global integer variables with integer arrays. When and how should we update these arrays? In `mouseClicked()`, we should update one element of each array, meaning we are updating where one of the circles is located. This means we also need a global `counter` variable to keep track of which circle we are currently updating. Have the student write the code so that after we update the arrays, we also update the counter and reset if if needed.

Now, update `paint()` so that it is always drawing 10 circles using the positions stored inside the arrays. For now, just make the program work with 10 black circles with width and height 50.

Now, have the student figure out how to make the sizes of the circle random and store them accordingly.

Lastly, make the colors random as well.

We have hardcoded the fact that there will always be 10 random circles in our applet (and once we go beyond 10, the first one on the canvas is replaced). Let's replace the 10 with a global variable that we can change dynamically to allow for however many circles we would like. (This is not reflected in the solution code.)

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
