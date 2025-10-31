### CHECK-IN #1: CLASSES AND OBJECTS

**Classes-1**: What is an object? What is a class? Can you give an example of both?

**Classes-2,3**: Define a `Car` class with private instance variables for the car type (example: truck, jeep, etc.), color, and number of miles driven by the car.

**Classes-4**: Create a constructor for the `Car` class that takes in an argument for each instance variable.

**Classes-5**: Create an overloaded constructor that takes in the car type and color and sets the miles driven to 0.

**Classes-6**: In your main method, create two `Car` objects using each of your constructors.

### CHECK-IN #1: CLASS METHODS

**Methods-1,3**: Add getter methods for all of the instance variables. Then in your main method, print out the color and type of one of your `Cars` using the getter methods.

**Methods-2,3**: Add a `drive` method that increases the milesDriven by a given amount. Then in your main method, test the `drive` method.

- **Instructor Note**: Does the student know to call the `drive` method from `main` in order to test it?
- **Bonus**: If the amount is negative, print out a message and do not increase the mileage.

**Methods-4**: Add a `toString` method that returns a sentence in the form: "A red sports car that has driven 1500 miles." In your `main` method, use your `toString`method to print out one of your `Car` objects.

**Methods-5**: Write a method called `sameMileage` that takes in another `Car` object and returns `true` if both `Cars` have driven the same distance and `false` if they have driven different distances.

### CHECK-IN #1: STATIC VARIABLES AND METHODS

**Static-1**: What is a static variable? How is a static variable different from an instance variable?

**Static-2**: Create a static variable to keep track of the total number of `Cars`. Make sure that each time a new `Car` is created, the variable gets increased.

- **Instructor Note**: Does the student increase the `numCars` variable in both constructors?

**Static-3,4**: Create a static method that returns the number of `Cars`. Then, in your `main` method, call the static getter method you just created.

### CHECK-IN #1: COMPARABLE OBJECTS

**Comparable-1**: If we want to sort a list of our `Car` objects, what do we need to add to the `Car` class?

- **Instructor Note**: We are checking if the student knows that implementing Comparable allows the object to be sorted.

**Comparable-2**: Add the code to the class header to make this a comparable class.

**Comparable-3**: What method do we need to define to be able to compare `Car`objects? Define the `compareTo` method.

**Comparable-4**: What values does the `compareTo` method return? How do we choose which value to return?

- **Instructor Note**: The student should be able to explain when `compareTo`returns -1, 0, or 1.

**Comparable-5**: In your `main` method, create a third `Car` object, put all three of your `Car` objects into an array, sort the array, and finally, print each `Car` in the array.

### CHECK-IN #1: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/JM-Check-in-1-Additional-Project?skipMigration=1>

Create a comparable `Card` class. The class should have two integer instance variables, one for the rank and one for the suit. The ranks will be numbers from 1-13, and the suits will be the numbers from 1-4 (let 1 represent clubs, 2 diamonds, 3 hearts, and 4 spades).

Write a constructor that takes in 2 integers, one for the rank and one for the suit

Write getters for the rank and suit.

Write a `toString` method which returns a string in the form: "4 of spades" where the rank comes first and the suit comes second.

Write a `compareTo` method which orders cards by suit. If the suit is the same, then check which card has a higher rank.

In your main method, make an array of 10 cards with random values, sort the array, then print out all of the cards in the array. Make sure to test each method of the class as you go!

Make sure the student understands how we are using the numbers to represent each suit.

It may be helpful to start by only comparing the suit in the `compareTo` method, testing that, and then changing it to check the rank if the suits are equal.

**Bonus**: adjust the `toString` method so that instead of displaying 1, 11, 12, or 13, it displays Ace, Jack, Queen, and King.

**Bonus**: choose the cards in such a way that you cannot choose the same exact card more than once (i.e., you cannot select a card of the same rank and suit more than once).
