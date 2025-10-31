### TWO-DIMENSIONAL ARRAYS

A two-dimensional array represents a grid of values. Another way to think about it is an array of arrays.

When we create a two-dimensional array in Java, similar to creating a one-dimensional array, we have to tell the computer how many rows and how many columns we want to make room for. Show the student how to create a two-dimensional array in Java with: `int[][] arr = new int[10][5];`.

Show the student how to traverse through a two-dimensional array with a nested `for` loop and with a `for-each` loop. Make sure to point out the difference between `arr.length` (i.e. number of rows) and `arr[0].length` (i.e. number of columns).

### JS8 PROJECT 1: PRACTICE WITH 2D ARRAYS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS8-Practice-with-2D-Arrays?skipMigration=1>

1\. Write a method that takes in a 2D array of integers and returns the sum of all of the integers in the array.

2\. Write a method that takes in a 2D array of integers and returns the minimum of all of the integers in the array.

3\. Write a method that takes in an integer N and returns a 2D array of the NxN multiplication table. Then, print out the array in grid format.

4\. Write a method that takes in a 2D array of integers and returns an array (one-dimensional) of the averages of the integers in each row. Make sure the averages are returned as doubles!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS8 PROJECT 2: GRID DRAWER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS8-Grid-Drawer?skipMigration=1>

Create a program that prints out a 10x10 grid and continuously asks the user to pick a row index and a column index and places an **x** in that position. The user can use this program to draw a pattern, like a heart or a smiley face, in the grid. The program should print out the updated grid each time, and it should stop when the user enters -1.

You may need to show the student how to use `s.nextInt();` for the Scanner object to read in an integer input from the user.

For bonus, the student can print out the row and column indices with the grid to make the drawer easier to use. They can also have the program ask the user at the beginning for the dimensions of the grid.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS8 SUPPLEMENTAL PROJECT 1: SQUARE OF SQUARES

SOLUTION LINK :<https://repl.it/@JuniLearning/JS8-Square-of-Squares?skipMigration=1>

Ask the user for a numerical size for our square of squares. Then, fill a 2D array with perfect squares starting from 1. For example, if the input is 3, the program should print out:

1 4 9
16 25 36
49 64 81

MEDIUM

### JS8 SUPPLEMENTAL PROJECT 2: 2D ARRAY TO STRING

SOLUTION LINK :<https://repl.it/@JuniLearning/JS8-2D-Array-to-String?skipMigration=1>

Write a method called `arrToString()` that takes in a 2D array and returns a stringified version of the array in the following format: `[[0, 1, 2], [3, 4, 5], [6, 7, 8]]`

Make sure to use nested loops in your code!

CHALLENGING

### JS8 SUPPLEMENTAL PROJECT 3: MAGIC SQUARE

SOLUTION LINK :<https://repl.it/@JuniLearning/JS8-Magic-Square?skipMigration=1>

A magic square is a square grid of numbers in which the sum of the numbers across all rows, columns, and diagonals are equal. Write a method called `isMagicSquare()` that takes in a 2D array of integers and returns true if the array is a magic square, and false otherwise.
