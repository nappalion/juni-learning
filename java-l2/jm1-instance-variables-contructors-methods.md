### OBJECTS VS. CLASSES

An **object** represents a real-world entity that has its own properties and has operations that can be performed on it. For example, a `Dog` object might have a `name`, `age`, `weight`, and `isAlive`. You might be able to update its age (`updateAge()`) and check whether it's alive (`isAlive()`).

A **class** is the way an object is implemented in code. You can think of it as the template for each object which tells the computer which properties and operations it has. Each object is an **instance** of a specific class. We will go over how to implement a class today. By convention, class names start with a capital letter.

**Object-oriented programming** (OOP) is a style of programming that heavily uses this concept. This entire course will be focused on OOP!

Today, we'll be focusing on the fundamentals of OOP by implementing a `Dog` class. We will walk through the basic parts of the class one by one.

### JM1 PROJECT 1: DOG CLASS

PROJECT LINK:<https://repl.it/@JuniLearning/JM1-Dog-Class?skipMigration=1>

When we create a class in Java, we can create a new file in our project and name it after the name of the class. To create a new file in the Juni Portal, click on the topmost icon in the left sidebar, which opens the File browser. Have the student create a `Dog.java` file and start implementing the `Dog` class. The declaration starts with `public class Dog {...}`.

Progress through the following sections one by one, explaining each as we implement!

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### INSTANCE VARIABLES

**Instance variables** are the data fields that will be stored for each instance of the class. In this example, we'd like to store the `name`, `age`, `weight`, and `isAlive` for each `Dog`.

Instance variables can also either be public or private. **Public instance variables** can be accessed outside the class, while **private instance variables** can only be accessed inside the class. We will usually use private instance variables in this course.

Declaring our instance variables takes the form `[private or public] [type] [variable name];`. For example, `private String name;`. Have the student declare the instance variables inside our `Dog` class.

### CONSTRUCTORS

**Constructors** are methods that create an object of the class. A constructor method always has the same name as the class and has no return type.

Show the student how to create a constructor method that takes in initial values for `name`, `age`, `weight`, and `isAlive` and assigns the instance variables to the inputs. Make sure they understand the difference between the parameters/arguments of the method and the instance variables of the class.

Show the student how to use our constructor in our client code (i.e. `main()` method) to create a `Dog` named `fido` with the appropriate attributes.

Note that if an instance variable is not initialized by the constructor, the compiler initializes `ints` to 0, `doubles` to 0.0, `booleans` to false, and `Strings` and any other objects to null.

### GETTER AND SETTER METHODS

**Getter or accessor methods** return some information about the object without altering the object. Show the student how to write a getter for `age` in the `Dog` class. Have them write getters for the other private variables.

**Setter or mutator methods** changes at least one of the instance variables of the object. Show the student how to write a setter for `age` in the `Dog` class. Why is the return type `void`? Have the student write setters for the other private variables.

**Instructor note**: The student should be very familiar with methods at Java if they are in this course. If they need more practice, see module JS6 Methods in Java Level 1.

### TOSTRING METHOD

What happens right now if we try to print `fido`? It prints out something that looks like `Dog@3fee733d`. What do you think that means?

- It's printing a combination of the class name and something called a `hash code`, a type of identifier for Java objects.

The **toString method** of a class is invoked by `System.out.println()`. By default it prints out the above, but we need to set up our own `toString` method to get the output in a better format. Set up the`toString` method for the `Dog` class to return the string `Name: xxx, Age: xxx, Weight: xxx`.

Try printing `fido` again in the client code. What is happening behind the scenes?

Now that we have a basic class set up, make up some more ways for the student to use this class. For example, create another dog and simulate its weight loss!
