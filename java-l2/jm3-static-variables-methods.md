### JM3 PROJECT 1: QUIZ CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM3-Quiz-Class?skipMigration=1>

1\. Create a Quiz class with private instance variables for the student's name, the numerical score, and an array of 5 quiz questions.

2\. Create a default constructor that takes in 0 arguments.

3\. Create another constructor that takes in all 3 parameters.

4\. Create an overloaded constructor that takes in only the name and the score.

5\. Create a getter for the score.

6\. Create a getter for the letter grade (A >= 90, B = 80-89, C = 70-79, D = 60-69, F < 60).

7\. Create a toString method: when a Quiz object is printed, print out: "[name] received a grade of [letter_grade] on the quiz. A random question on the quiz was: \_\_\_"

8\. Make a Quiz object fully, including 5 quiz questions, and print it out.

**Instructor Note**: The student should be very familiar with arrays at Java if they are in this course. If they need more practice, see module JS7 in Java Level 1.

**Instructor Note**: Have the student write the class without the `numQuizzes` static variable. In the next section we'll come back and add it in!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### STATIC VARIABLES & METHODS

**Static variables** are shared by all instances of the class. They are generally used to track a total count or other statistic for the objects of a class as a whole. There is one shared value for a static variable for all instances of the class.

Have the student add a static variable to our Quiz class with `private static int numQuizzes = 0;`. When should this variable be incremented? We should update it in the constructor(s) every time a Quiz is created.

**Static methods** perform an operation for the entire class, so there is no specific object being modified in the method. Have the student write a static getter method that returns the total number of quizzes.

To invoke a static method, we use the name of the class: `Quiz.getNumQuizzes()`. Have the student create two more Quiz objects (they can use the same array of questions) and print out the number of total quizzes after each quiz is created.

Note that all methods inside the `Main` class must be static.

### JM3 PROJECT 2: HOUSE CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM3-House-Class?skipMigration=1>

1\. Create a House class with private instance variables for the house's address, price, and square footage. Also create a private static variable for the total number of Houses.

2\. Create a constructor that takes in all 3 parameters.

3\. Create getters for the price, square footage, and total number of houses.

4\. Create a toString method that prints out the address, price, and square footage of the house.

5\. Make three House objects and store them in an array of Houses. (As a hint, think about how we make an array of integers - if we want to store Houses in our array instead of integers, what should we change?)

6\. Create a `compareTo()` method that sorts prices by price. If there's a tie, then it should sort by number of square feet.

7\. Sort your array of Houses. Then, iterate through the array and print out each House.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### COMPARETO METHOD

What if we want to sort these Houses by their price? We have to "teach" the computer how to compare one House to another House and decide which one should come before the other.

The **compareTo** method of a class takes in another instance of the class and compares `this` instance against that one. The method should return -1 if `this` instance is smaller, 1 if `this` instance is larger, and 0 if it is a tie.

Work with the student to set up and write the `compareTo()` method in the House class. Remember, to access the price and square footage of the other House we take in as input, we have to use our getters. If the prices are tied, let's use the square footage as a tiebreakers. If the square footage is still tied, then the houses are tied.

When we define a `compareTo()` method for a class, we have to add `implements Comparable<House>` after `public class House`.

Now, we can call `Arrays.sort(arr)` on our array of Houses! Do this before we print out the array, and make sure the array prints out in sorted order. If the student is unfamiliar with `Arrays.sort()`, you can show them that calling `Arrays.sort()` on an array of integers automatically sorts the array from smallest to largest. Don't forget to `import java.util.*`!

For more practice, have the student update the Quiz class to allow us to sort an array of Quizzes by grade!
