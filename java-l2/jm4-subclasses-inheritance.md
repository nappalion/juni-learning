### SUBCLASSES

A **subclass** is a class that inherits from another class! Usually we create a subclass when we want to inherit the attributes and functionality of another class, but we also want to add some additional attributes and/or change some of the functionality slightly. The class a subclass inherits from is called the **superclass**.

A subclass inherits all of the public instance variables and methods from its superclass. It may also have its own additional instance variables and methods. However, if a subclass wants to access a private instance variable of its superclass, it has to use a getter method.

We'll learn about creating subclasses by walking through an example in our first project, the Rectangle and Square classes.

### JM4 PROJECT 1: RECTANGLE AND SQUARE CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM4-Rectangle-and-Square-Class?skipMigration=1>

Create a Rectangle class with private instance variables for the the rectangle's width, height, and color. Write two constructors, one that takes in all of the variables and one just for width and height. Also write methods for `getArea()`, `getPerimeter()`, and `toString()`.

Now, let's create a Square class that is a subclass of Rectangle. Create a new file in repl.it for the Square class. We use the keyword `extends` to indicate hierarchy, so to set up the class, we write `public class Square extends Rectangle {...}`. With this inheritance, this means that the Square class has inherited the `getArea()`, `getPerimeter()`, and `toString()` methods from Rectangle.

In the constructor for Square, we only need to take in one side length (since squares have equal sides) and then use the constructor for Rectangle. To do this, we call `super()`, which is a special keyword that calls the parent constructor. Let's write two constructors for Square: one that takes in the side length and calls `super(sideLength, sideLength)`, and one that takes in the side length and color and calls `super(sideLength, sideLength, color)`. It's particularly important for the student to understand that because `super()` calls the parent constructor, it needs to be called with the exact correct order and number of parameters. Note: If `super()` is used, it must be used in the first line of the subclass' constructor.

Have the student make a Rectangle object and a Square object and print them out. Why are we able to print out the Square object even though we haven't defined a `toString()` method for it?

Let's pretend we're in an alternate universe where the area of a square is actually equal to 2 _ sideLength _ sideLength. We can actually redefine the `getArea()` method for the Square. This is called **method overriding**. Note that to access the `width` or `height` of the Square, we have to use a getter since they are private instance variables. Have the student try this out.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM4 PROJECT 2: BOOK AND PICTUREBOOK CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM4-Book-and-PictureBook-Class?skipMigration=1>

**Instructor note**: The student should add to their Book class from JM2 Project 2 for this project.

1\. Create a PictureBook class that is a subclass of the Book class. It should have an additional private instance variable for the illustrator of the PictureBook.

2\. Create a constructor for PictureBook that takes in all four instance variables.

3\. Create a getter and setter for the illustrator, and a toString method for the PictureBook. Then, create three PictureBook objects with information of your choosing.

4\. Write a method `hasSameIllustrator()` that takes in another PictureBook and returns true or false depending on whether they have the same illustrator. Test out this method on the PictureBooks you created.

5\. Write a method `isSameBook()` that takes in another PictureBook and returns true or false depending on whether they have the same author, title, and illustrator. . Test out this method on the PictureBooks you created.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JM4 PROJECT 3: LESSON AND DANCELESSON CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM4-Lesson-and-DanceLesson-Class?skipMigration=1>

1\. Create a Lesson class with private instance variables for the duration, number of students, and subject of the lesson. The constructor should take in all 3 of these variables, and the toString method should print out all 3 of these variables.

2\. Write a compareTo method that allows us to sort the lessons by duration.

3\. Make three Lesson objects and store them in an array of Lessons. Sort the array, then iterate through the array and print out each Lesson.

4\. Create a DanceLesson class that is a subclass of the Lesson class. It should have additional private instance variables for the difficulty level of the DanceLesson (1 = easy, 2 = medium, 3 = hard) and the type of dance.

5\. Create a constructor for the DanceLesson class that takes in all instance variables. The subject of a DanceLesson class should always be "dance."

6\. Make two DanceLesson objects and add them to the existing array of Lessons before they are sorted. Try printing the sorted array again. Why did this work, even though the DanceLesson class has no compareTo or toString method?

7\. Write a method `hasSameDifficulty()` that takes in another DanceLesson and returns true or false depending on whether they have the same difficulty level. Test out this method on the DanceLessons you created.

8\. Write a method `easierThan()` that takes in another DanceLesson and returns true or false depending on whether this DanceLesson is easier than the other one. Test out this method on the DanceLessons you created.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
