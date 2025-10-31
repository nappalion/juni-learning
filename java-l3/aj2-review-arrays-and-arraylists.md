### ARRAYS

An **array** is a data type that can store multiple elements in order. All the elements in an array have to be of the same type. Additionally, once our array is created we can't change its size.

When we first create an array we need to specify the type, the name, and the size.

Show the student how to initialize an array by typing `int[] arr = new int[10]`.

- Emphasize that once we create an array of a certain size, we can't change the size later on.

If we already know which elements we want to put into an array, we can declare it like this: `int[] arr = {1,2,3}`.

We don't just have to use integers! We can store any type of data inside of an array!

- Show the student examples of arrays that store different types of data (ex. Strings, doubles, booleans, etc.)
- Emphasize that arrays can only store elements of the same type, and that just like variables we can't change the type of the array later on.

Now let's learn how to get a specific element in an array. Every element in an array has an index. The **index** tells us the position of the element. The first index in an array is 0, and it counts up by 1 for each new element in the array. If we want to get a specific element in an array, we can specify it's index inside of square brackets (`[]`).

- Show the student how to get a value. Then set it to something else.
- Quiz the student by asking them to print the first, the last, and other elements in the array.

To find the length of an array, we can use the length property, which returns the length of the array (ex. `arr.length`).

- Emphasize that the length of an array always stays the same, even when you haven't initialized all the elements.

To print an entire array, we can't simply call `System.out.println(arr)`(which prints a memory address). Instead, we have to loop through the array and print the elements one by one!

- Demonstrate how to print the entire array with a for-loop

### AJ2 PROJECT 1: ARRAY PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ2-Array-Practice?skipMigration=1>

Write a method which takes in an array of numbers and returns an array with each number doubled.

Write a method which takes in an array of numbers and returns the sum of the even numbers in the array.

Write a method which takes in a number n and returns an array with n random doubles between 15 and 100. Hint: use `Math.random()` to get a random double between 0 and 1. Then change it so that it's between 15 and 100.

Write a method which takes in an array of words and returns the sum of all their lengths.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### TWO-DIMENSIONAL ARRAYS

A **two-dimensional array** represents a grid of values. Another way to think about it is as an array of arrays.

When we create a two-dimensional array in Java, we have to tell the computer how many rows and how many columns we want to make room for, similar to how we create a one-dimensional array.

- Show the student how to create a two-dimensional array in Java with: `int[][] arr = new int[10][5];`.
- Show the student how to traverse through a two-dimensional array with a nested for loop and with a for-each loop.
- Make sure to point out the difference between `arr.length` (i.e. number of rows) and `arr[0].length` (i.e. number of columns).

### AJ2 PROJECT 2: TWO-DIMENSIONAL ARRAY PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ2-Two-Dimensional-Array-Practice?skipMigration=1>

Ask the user for a size and create a square two-dimensional array of that size. Store the sum of the row and column indices in each slot. (For example, the element in the first row and the third column would store 2 because 0 + 2 = 2).

Write a method that returns the maximum of a two-dimensional array.

Write a method that takes in two dimensions (row, column) and returns a two dimensional array with those dimensions that contains random doubles between 0 and 10.

Write a method which takes in a two-dimensional array of numbers and an integer n. The method should return true if n is in the array and false otherwise.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### ARRAYLISTS

Arrays are helpful, but they have a lot of limitations. For example, we can't change the size of an array after we create it, and there are no built in methods for inserting, deleting, or printing elements. If we wanted to insert or delete an element, we would have to manually shift all the necessary elements.

**ArrayLists** were built to solve these problems. ArrayLists have no fixed length and they have methods for insertion, deletion, and printing.

In order to use ArrayLists, we have to import them into our project by typing `import java.util.ArrayList;`

ArrayLists must contain objects instead of primitive types (int, double, boolean, etc.). If we want to store these primitive types we can use the corresponding **wrapper object**.

Show the student how to initialize an ArrayList, iterate through it, and use `add()`, `get()`, `set()`, and `remove()`.

### PRIMITIVE WRAPPER OBJECTS (ADVANCED CONCEPT)

**Instructor Note:** The information contained in this concept section go into greater depth than is needed to succeed in the course. This is meant for students that are curious or advanced.

A **primitive wrapper object** is an object that stores a primitive type, but also includes other useful methods for manipulating the data. For each primitive type there's a corresponding wrapper object.

Oftentimes the wrapper object will just be the name of the primitive type with the first letter capitalized (ex. int → Integer, double → Double, char → Character).

ArrayLists can only store objects, so they use primitive wrapper objects to store primitive types. We always have to specify the wrapper object in the definition.

Outside the definition, we can just use regular primitive types with ArrayLists and Java will automatically convert them to and from wrapper objects.

This automatic conversion between primitives and wrappers is called **auto-boxing** and **unboxing**.\*\*\*\*

### AJ2 PROJECT 3: ARRAYLIST PRACTICE

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ2-ArrayList-Practice?skipMigration=1>

Write a method which takes in an ArrayList of numbers and returns an ArrayList containing all of the even numbers.

Write a method which takes in an ArrayList of numbers and returns true if two distinct numbers in the ArrayList sum to zero. The method should return false otherwise.

Write a method which takes in an ArrayList of numbers and returns the ArrayList with the smallest number removed.

Write a method which takes in an ArrayList of numbers and returns the ArrayList with the sum of all the numbers added to the ArrayList.

**Instructor Note:** Note that the last two problems will modify the inputted ArrayList. This is because we're passing in a reference to the actual ArrayList, not just creating local copy for the method.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ2 SUPPLEMENTAL PROJECT 1: TEST SCORES

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ2-Test-Scores?skipMigration=1>

Let's create a program which calculates a student's grade in a class based on their test scores:

- 1\. Ask the user to enter their name and the class that they're calculating their grade for.
- 2\. Ask the user for the number of tests they are taking.
- 3\. Create an array to store all the test scores, and then ask the user to input their score for each test.
- 4\. Write a method `double average(int[] scores)` which returns the average of the scores in a given array.
- 5\. Write a method `String letterGrade(double average)` which returns the letter grade for the given average score.
- 6\. Tell the student their grade for the class by calling the methods you just wrote.

MEDIUM

### AJ2 SUPPLEMENTAL PROJECT 2: MATRIX ADDITION 

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ2-Matrix-Addition?skipMigration=1>

**Instructor Note:** If your student is not familiar with matrices, spend a little bit of time explaining what they are. Show the student some basic problems regarding matrix addition. Make sure to remind them that we only add corresponding entries. Also remind them that the matrices that we add together must have the same dimensions.

**Instructor Note:** If necessary, assign extensions of this project to students. (ex. matrix subtraction or scalar multiplication)

In this project we want to add two matrices together and print the result.

- 1\. Ask the user how many rows and columns the two matrices will have.
- 2\. Ask the user to enter each element in the first matrix.
- 3\. Ask the user to enter each element in the second matrix.
- 4\. Add the two matrices together.
- 5\. Finally, print the result.

MEDIUM

### AJ2 SUPPLEMENTAL PROJECT 3: SANDWICH ORDERS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ2-Sandwich-Orders?skipMigration=1>

**Instructor Note:** Make sure that the student uses the `equals()` method when comparing Strings!

At the renowned restaurant Juni Eats, chefs work around the clock to make sure they can create delicious sandwiches. However, chefs don't always have the time to read through an entire order; they prefer to read an abbreviated version.

- 1\. Create an ingredient list by using an ArrayList.
- 2\. Create a method `ArrayList,String> getOrder(ArrayList ingredientList)` which returns an ArrayList of all the ingredients that the customer wants on their sandwich. For each ingredient in the list, ask the user to type "YES" or "NO". If they type "YES", add the ingredient to their order.
- 3\. Create another method, `String orderConverter(ArrayList order)`, which returns an order that's been converted into an abbreviated String. The abbreviation should consist of the first letter of each ingredient in the order. For example, if the order includes lettuce, tomato, ketchup and mayonnaise, the abbreviation should be "ltkm".
- 4\. Using your methods, get and convert the user's order, and then print it out!
