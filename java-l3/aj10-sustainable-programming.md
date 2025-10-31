### NESTED CLASSES

**Reference Code**: <https://repl.it/@JuniLearning/AJ10-Nested-Classes>

Before we move on, it's important to introduce some new concepts that will improve the functionality & readability of our programs. The first of these is nested classes.

A **nested class** is a class inside of a class. When this occurs, the **outer class**is the class that contains the nested class. There are two types of nested classes: static nested classes, and inner classes.

No matter what type of nested class it contains, the outer class always has access to all of its members. Nothing is private to the outer class.

**Static nested classes** are essentially regular classes that have been put inside another class for convenience. They interact with the outer class in many of the same ways that a regular class would:

- It can be instantiated without instantiating the outer class.
- It must have a reference to an outer class instance in order to access public instance members. It never has access to private instance members, just like with any regular class.
- However, unlike regular classes, static nested classes have access to all static members of an outer class, even if they're declared private.

**Inner classes** create objects that live inside an instance:

- You can't create an inner class object without first creating an outer class object for it to live in.
- Inner class objects have access to all members of it's outer class object, whether instance or static, public or private. Inner classes also cannot have static variables or methods.
- A good way to check if we need an inner class is to see if there is a HAS-A relationship. An outer class HAS-A inner class.

### AJ10 PROJECT 1: JUNI BAKERY

PROJECT LINK:<https://replit.com/@JuniLearning/AJ10-Juni-Bakery-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ10-Juni-Bakery?skipMigration=1>

Emphasize the HAS-A relationship between the `Bakery` class and the `Worker` and `BakedGood` classes. Help the student understand why this would be an appropriate situation to have a nested class.

Identify the instance variables of the given nested classes. Determine what information will need to be collected in order to create an object of that type.

Start implementing the `hireWorkers()` and `addBakedGoods()`methods. Use a scanner to get user input. Use `nextLine()` instead of `next()` for String input in order to get more than one word at once. After using `nextInt()` or `nextDouble()`, make sure to call `nextLine()`immediately afterwards in order to consume the trailing newline character.

Implement the `toString()` method. Finally, test your code by creating a Bakery object, hiring workers, adding baked goods, and printing the result.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GENERICS

**Reference: **<https://repl.it/@JuniLearning/AJ10-Node-Class>

Here is an example of a `Node` class. You may notice something odd about the code. Instead of established types (int, double, String), this class employs the use of the placeholder `T` for the types of its instance variables. These placeholders are known as **generics**.

Using generics is very common when implementing data structures. It allows us to wait until the data structure is actually used before we specify what type of data it stores.

For example, when the Java programmers wrote the `ArrayList` class, they didn't know what type of data the programmer would want to store. Generics allowed them to wait until the ArrayList was actually used, rather than when they were writing the class.

- If your student is familiar with the `Comparable` interface you can use that as another example as well!

### AJ10 PROJECT 2: ANYTHING ARRAY

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ10-Anything-Array?skipMigration=1>

Help the student create a new file for their Node wrapper class.

The Node class should have a single instance variable of type `T` that can store any type of data. Help the student use generics to write a constructor, a getter, a setter, and a `toString()` method.

Practice creating Node objects. Test the getter and setter methods, as well as the `toString()` method by printing out a Node.

Finally, create an array of type Node, and add various types of objects. Make sure to print the array at the end!

**Instructor Note:** When calling the Node constructor, explain that we can either explicitly declare the type ( `new Node("test")`) or we can use **diamond syntax** to have the computer infer the type (`new Node<>("test")`).

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### EXCEPTION HANDLING

**Reference Code: **<https://repl.it/@JuniLearning/AJ10-Exceptions>

**Exceptions** alert us when something has gone wrong in our program. You've likely seen many exceptions before, such as the `IndexOutOfBoundsException` or `NullPointerException`.

- Ask the student if they can think of any other exceptions that they've seen, and discuss why they were thrown.

Exceptions aren't just for bugs. Sometimes things go wrong that are outside of our control, and exceptions can help us handle these problems without the program crashing entirely.

In the future, we'll want to use exceptions that are more specific than the ones built into Java. We can create our own exceptions by writing a class that extends the `Exception` interface, or any of it's sub-interfaces.

There are two main types of exceptions: runtime exceptions and checked exceptions.

**Runtime exceptions** are caused by mistakes that we make (aka bugs), and they can always be avoided. If we're getting runtime exceptions, we shouldn't try to handle them, we should fix our code!

**Checked exceptions** are caused by circumstances outside of our control, and they can't always be avoided. These are the exceptions that we want to handle.

- Give a few examples of checked exceptions, such as when we're working with external files, streams, or databases.

When a problem arises, we can **throw** an exception, which is like sounding an alarm that there's an emergency. We stop doing what we normally do, and focus entirely on handling the exception. We won't return to our normal activities until we handle the exception. A method can handle an exception in one of two ways:

1.  Handle it immediately (with a try-catch block)
2.  Declare it and handle it somewhere else.

The first option is to handle it immediately with a **try-catch block**. A try-catch block is like a safety net that we put around sections of our code. If an exception is thrown in a try-catch block, we'll immediately jump down to the catch statements where we can tell the computer how to handle the problem. Once we catch an exception, everything returns to normal.

If we don't want to handle the exception in the method, we have to declare it with the `throws` keyword in the method heading. Then, when an exception is thrown we'll pop the method off the call stack, and try to handle it in the next one. If it isn't handled in that method, we'll pop it off the call stack and try to handle it in the next one. This will continue until we handle the exception, or the call stack is emptied and our program crashes.

### AJ10 PROJECT 3: EXCEPTION PRACTICE

PROJECT LINK:<https://repl.it/@JuniLearning/AJ10-Exception-Practice-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ10-Exception-Practice?skipMigration=1>

Work closely with your student to complete the practice problems:

1.  `printFile()` - The given file name doesn't exist! Handle the FileNotFoundException.
2.  `getInteger()` - Assuming that the user types in something other than an integer, handle the InputMismatchException.
3.  `startsWithVowel()` - Assuming that the input word inevitably remains null, handle the NullPointerException.
4.  `divide()` - Assuming that method tries to divide by zero, it will throw an ArithmeticException. In order to be more precise, create your own custom exception named DivideByZeroException, and throw it if the second number is 0.

For the `divide()`method, help the student create their own custom exception. The body of the class can be completely empty. Then throw the exception when the second number in the `divide()` method is zero.

**Instructor Note:** Make sure that the custom exception extends the `Exception` class so that it either has to be declared or handled. Note that if they extend the `RuntimeException` class the compiler won't require us to declare or handle the exception.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
