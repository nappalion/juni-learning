### ARRAYS

An **array** is an ordered list of elements, which can be things like integers, double, booleans, or strings.

In Java, when we create an array, we have to tell the computer up front how many elements the array will have room for. Show the student how to create an array in Java with: `int[] arr = new int[10];`.

Show the student how to get and set the value of an element of a list (e.g. `arr[0]`) and how to loop through the elements in a list (particularly using `arr.length` in our loop) and update each element.

In order to print an array in Java, we can't simply call `System.out.println(arr)`(which prints a memory address). We have to loop through the array and print the elements one by one!

A shortcut for creating an array where we already know which elements we want to put into the array is: `int[] arr = {1,2,3}`.

Go through as many examples as needed, in particular how to work with arrays storing elements other than `ints`.

Note that in Java, arrays of integers a pre-initialized to 0s, arrays of doubles are pre-initialized to 0.0s, arrays of booleans are pre-initialized to false, and arrays of Strings are pre-initialized to `null`.

### JS7 PROJECT 1: PRACTICE WITH ARRAYS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Practice-with-Arrays?skipMigration=1>

1\. Create and print an array containing the first 10 perfect squares.

2\. Write a method that takes in an array of integers and returns true if the first and last elements in the array are the same, otherwise return false.

3\. Write a method that takes in an array of integers and returns the sum of the integers in the array.

4\. Write a method that takes in an array of strings and returns the total number of letters of all the strings.

5\. Write a method that takes in an array of integers and returns true if the integer 0 is contained within the array.

6\. Write a method that takes in an integer N and returns an array with N random doubles between 0 and 10. In your main method, call this method and print out the resulting array.

7\. Bonus: Write a method that takes in an array of integers and returns an array with the integers reversed.

8\. Bonus: Write a method that takes in an array of integers and returns the array with the smallest and largest elements swapped.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS7 PROJECT 2: FORTUNETELLER

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Fortuneteller?skipMigration=1>

Create an array of as many fortunes as you would like, and have the computer randomly print one of them out!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### ARRAYLISTS

Arrays are helpful, but they have a lot of limitations. For example, we can't change the size of an array after we create it, and there are no built in methods for inserting, deleting, or printing elements. If we wanted to insert or delete an element, we would have to manually shift all the necessary elements.

**ArrayLists** were built to solve these problems. ArrayLists have no fixed length and they have methods for insertion, deletion, and printing. In order to use ArrayLists we have to import them into our project by typing: `import java.util.ArrayList;`

ArrayLists must contain objects instead of primitive types (int, double, boolean, etc.). If we want to store these primitive types we can use the corresponding **wrapper object**.

Show the student how to initialize an ArrayList, iterate through it, and use `add()`, `get()`, `set()`, and `remove()`.

### JS7 PROJECT 3: PRACTICE WITH ARRAYLISTS

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-ArrayList-Practice?skipMigration=1>

1\. Write a method that takes in an integer N and returns an ArrayList with N random integers between -50 and 50. In your main method, call this method and print out the resulting list.

2\. Write a method which takes in an ArrayList of numbers and returns an ArrayList containing all of the even numbers.

3\. Write a method which takes in an ArrayList of numbers and returns the ArrayList with the smallest number removed.

4\. Write a method which takes in an ArrayList of numbers and returns the ArrayList with the sum of all the numbers added to the ArrayList.

5\. Write a method that takes in an ArrayList of numbers and modifies the list by dividing multiples of 3 by 3.

6\. Write a method that takes in an integer N, and returns an ArrayList with N words that the user types in. In your main method, call this method and print out the resulting list.

7\. Write a method that takes in an ArrayList of strings and inserts the string "MIDDLE" in the middle of the list. This method will modify the original list.

**Instructor Note:** Note that the last three problems will modify the inputted ArrayList. This is because we're passing in a reference to the actual ArrayList, not just creating local copy for the method.

Take some time to introduce your student to the `size()` and `add()`methods, as they will be used in the next project!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS7 PROJECT 4: HIGH SCORE LIST

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-High-Score-List?skipMigration=1>

Create a high score list! Every time a new score is entered, insert it into the correct position. The list should be sorted from biggest to smallest.

The original list can either start out empty, or be initialized with hardcoded values. If there are values to begin with, make sure that they are sorted correctly!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### JS7 SUPPLEMENTAL PROJECT 1: LUCKY ARRAY

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Lucky-Array?skipMigration=1>

Write a method called `isLucky()` which takes in an array of integers and asks the user for their lucky number. If the lucky number is in the array, the method should return true, and otherwise it should return false. To test the method, create an array of 10 random integers. Print out whether the array is lucky, and then print out the numbers in the array.

MEDIUM

### JS7 SUPPLEMENTAL PROJECT 2: ARITHMETIC SEQUENCE

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Arithmetic-Sequence?skipMigration=1>

An arithmetic sequence is a sequence of numbers such that the difference between consecutive terms is the same. For example, [5, 7, 9, 11] is an arithmetic sequence because the difference between each consecutive pair of numbers is 2. An arithmetic sequence is defined by three numbers: a, the first term; n, the number of terms; and d, the common difference. In the example given, a = 5, n = 4, and d = 2.

Write a method called `generateArithSeq()` which takes in a, n, and d and returns an array with the resulting arithmetic sequence. To test the method, call this method a few times with varying inputs and print out the resulting array.

CHALLENGING

### JS7 SUPPLEMENTAL PROJECT 3: STRING TO ARRAY

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-String-to-Array?skipMigration=1>

Write a method called `strToArr()` that takes in a string and returns an array where each element in the array is one letter from the string. For example, if the string passed in is "Java" then the method should return the array ['J', 'a', 'v', 'a'].

Then, write another method called `strToArr2()` that takes in a string and returns an array where each element in the array is every other letter from the string, starting from the first letter. For example, if the string passed in is "code," then the method should return the array ['c', 'd']. If the string passed in is "array," then the method should return the array ['a', 'r', 'y'].

CHALLENGING

### JS7 SUPPLEMENTAL PROJECT 4: TOO MUCH REVERSING

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Too-Much-Reversing?skipMigration=1>

Write a method that takes an array of strings and returns an array which has 1) each of the strings reversed, and 2) the order of the strings in the array reversed. For example, if the input is ["horse", "cowboy", "yeehaw"], the method should return ["waheey", "yobwoc", "esroh"]. Hint: you may want to write a helper method which just manages the task of reversing a single string.

CHALLENGING

### JS7 SUPPLEMENTAL PROJECT 5: AIRLINE MANAGEMENT

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Airline-Management?skipMigration=1>

Transatlantic Airlines needs your help in managing its reservation system. Its smallest airplane has five seats, and we will use a boolean array to represent whether each seat has been reserved ("true" means the seat has been booked, and "false" means the seat has not been reserved). Write a program that continuously asks the user which seat they would like to reserve (between 1-5), lets the user know in the case that seat has already been reserved, and repeats until all seats are reserved.

In this program, you will need to write two methods: `isFull()` returns true if all seats have been reserved, and false otherwise. `reserveSeat()` takes in a seat number and reserves that seat if it is not already reserved (the method returns true if it is able to reserve that seat, and false otherwise). Be sure to note that the seat numbers start at 1, not 0!

MEDIUM

### JS7 SUPPLEMENTAL PROJECT 6: SONG SHUFFLER

PROJECT LINK:<https://repl.it/@JuniLearning/JS7-Song-Shuffler-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/JS7-Song-Shuffler?skipMigration=1>

Starting with the list of songs, shuffle the list and print the result.

There are multiple ways to do this, but one strategy is to randomly move every song one at a time from the original list to the shuffled list.

If necessary, remind your student how to create a `Random` object to generate random integers.
