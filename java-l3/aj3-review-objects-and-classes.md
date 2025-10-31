### OBJECT-ORIENTED PROGRAMMING

**Reference Code**: <https://repl.it/@JuniLearning/AJ3-Flower-Class>

**Instructor Note:** Refer to the reference code to familiarize yourself with the completed Flower class. Then write the Flower class with your student as you review the concepts.

**Object oriented programming** (or OOP) is when we use **objects** to store our data.

An object in computer science is similar to an object in real life - it has characteristics, behaviors, and identity.

For example, a car is an object that has certain characteristics like color, speed, and price. It also has different behaviors such as accelerate, slow down, and turn. Finally every car has its own unique identity, meaning that it's separate and distinct from all other cars, even if they share everything in common.

Objects in computer science also have characteristics, behavior, and identity. Objects will be essential in creating complex projects in the future.

We often call objects **instances**. This is because an object is an instance of a class. A **class** is the code that allows us to create an instance. Think of a class as a blueprint rather than an actual object itself.

We can create a class by using the `class` keyword. We generally have a separate file for each class.

- Create a new file and demonstrate how to create a Flower class.

### PUBLIC AND PRIVATE INSTANCE VARIABLES

**Instance variables** store information about a particular instance. Every object has its own copy of instance variables, so one object might have different values for it's variables than another object of the same type.

**Public variables** allow anyone to access, read, and change the variable.

**Private variables** can only be accessed within the class code itself, preventing outside things from accessing it, even the main method!

It's generally best practice to make all variables private, but occasionally there are exceptions to that rule.

- Create instance variables to store the name, color, maintenance level, number of petals, and whether it's perennial or not.
- Make sure that all the instance variables are private!

In contrast to instance variables, methods generally need to be public so that we can access them from other files (such as Main.java).

Sometimes, our methods should be private: consider the case where there's sensitive information being accessed and calculated within a class's code. We don't want random people to be able to call our private method!

### CONSTRUCTORS

A **constructor** is a method that creates an object. An object can have more than one constructor.

When we don't pass any parameters to a constructor, it's called a **default constructor**.

When we pass some parameters into the constructor, it is called an **overloaded constructor**. Java will know which constructor to use based on the arguments being passed through.

- Work with the student to make a Flower constructor that uses all the parameters, none of the parameters, and some of the parameters.
- Create instances of the Flower class in main using all three constructors.

### CLASS METHODS

It's generally best to make all our instance variables private so that they can only be accessed within the class. However, there are many cases when we want to access or change an instance variable.

In these cases we can use public **getter and setter** methods. \*\*\*\*

**Getters** allow us to get specific instance variables and **setters** allow us to set them.

- Work with the student to create getter and setter methods for the Flower class.
- Make sure to focus on the return types and parameters for these methods and make sure the student understands the difference between these methods.

It's often useful to print out an object. Since we can only print Strings, we need to write a `toString()` method that can convert the object into a String.

- Show the student how to override the `toString()` method in the Flower class to print out the instance variables.
- Show your student how to use common escape characters such as `\n` and `\t` .

### AJ3 PROJECT 1: STUDENT CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ3-Student-Class?skipMigration=1>

**Instructor Note:** We'll make adjustments to this project later in the module to review additional OOP concepts. Make sure that the student clearly understands how everything works.

Guide the student to the best data types for each of the instance variables. Make sure that they're all declared as private.

Make sure that the `toString()` method formats the output into a coherent sentence rather than just returning the values of the variables.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### STATIC VARIABLES AND METHODS

Say we want to keep track of how many students we have. We can use a static variable to do so.

A **static variable**, also known as a **class variable**, is a variable that belongs to the class rather than an instance. This means that you can use a static variable without even creating an instance! If you do create instances, they all share the same variable rather than having separate copies.

Let's add a static variable named `numStudents` to keep track of the number of students in the program.

Now let's add a getter method. Because static variables act on entire classes, we call the getter method for the static variable on the entire class.

- Show the student how we might get `numStudents` by typing `Student.getNumStudents()`.
- Show how we can get the same thing by calling the method on an instance.

### INHERITANCE AND SUBCLASSES

Let's go back to the Flower class. We've talked about flowers in general. What if we wanted to talk about a specific type of flower, such as a Peony? We can use inheritance to do this.

**Inheritance** allows one class to inherit things from another class while still having its own unique properties.

A **subclass** is a class that inherits from a **superclass**. Sometimes we call the subclass the **child** and the superclass the **parent**.

A subclass inherits all instance variables (including private ones) and all public methods from its superclass. However, subclasses do not inherit constructors, static methods, or private methods.

To inherit from another class we use the `extends` keyword. A class can only extend one class.

- Show the student how to create a subclass of Flower called Peony, and add a new instance variable to denote the type of Peony we're referring to. (There are six types of Peonies: Anemone, Single, Japanese, Semi-Double, Double, and Bomb.)
- **Instructor Note:** You can easily do this activity with a different kind of flower that the student is more familiar with.

Subclasses don't inherit constructors, so we need to write our own! However, we can type `super()` to call the superclass constructor. This will often be the first thing we do in the subclass constructor.

- Show the student how to create a constructor with `super()`.

Now that we have a constructor, let's instantiate our subclass in our main method.

- Once you create a Peony, ask the student if we are able to use the getter and setter methods from the Flower class. Why are we allowed to do this?

Have the student create another subclass which extends the Flower class on their own.

### AJ3 PROJECT 2: BAKEDGOOD CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ3-Baked-Good?skipMigration=1>

**Instructor Note:** We'll make adjustments to this project later in the module to review additional OOP concepts. Make sure that the student clearly understands how everything works.

Allow the student to code this project more independently using the skills they've already reviewed.

Help the student think through the best data types for each instance variable.

Help the student with the parameters and return types of the getters and setters.

For the `toString()` method, help the student form a coherent sentence using the given information rather than just returning the values.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### ABSTRACT CLASSES AND METHODS

If we have multiple classes that share the same code, we can create a common parent that they can inherit that code from. That way we don't have to write the same code for each child class!

However, sometimes we never want to instantiate the parent. In this case we could declare the parent as **abstract**.

An **abstract class** can't be instantiated, it can only be inherited by other classes.

Within an abstract class we can have abstract methods. **Abstract methods**are methods can only be implemented by subclasses.

- Return to the BakedGood class. Have the student create an abstract method to calculate the price of a BakedGood. Make sure to make the class abstract so that it can have an abstract method.
- Create a Bread subclass with an instance variable for `loafSize`(values can be "small", "medium", or "large").
- Implement the method to get the price of a loaf of bread using the `loafSize`.

### INTERFACES

An **interface** is like a template for a class. It tells the class what methods it should include, but it doesn't actually implement them. It's similar to an abstract class, but it doesn't contain any instance variables, and none of the methods can be implemented.

We use the `implements` keyword to implement an interface. Unlike abstract classes, we can implement as many interfaces as we want! Additionally, we can extend a superclass and implement an interface at the same time.

- With your student, create an interface named `ForSale` that contains a single method that returns whether the bread is for sale or not.
- Show the student how the `Bread` class can implement the `ForSale` interface.

We often want to compare objects in Java, but it's not always obvious how we should go about doing this. We can implement the `Comparable` interface so the computer can know how to do this!

Let's write a `compareTo()` method in the `BakedGood` class to compare the number of ingredients of two baked goods.

- Ask the student what they think the return type should be. Explain why we should use negative and positive integers.
- Show the student how to implement the rest of the method in the `BakedGood` class.

### ENUMS

Sometimes we want to restrict the possible values that a String variable can have. For example, say we have a variable named `weekday` that stores the name of the day of the week. The only values we want the variable to contain are Monday, Tuesday, Wednesday, Thursday, Friday, and Saturday, but since it's a String, it could be set to something entirely different.

To restrict the possibilities, we can use an **enum**. An enum is similar to a class because it creates a new type. However, instead of creating an object, it represents a group of **constants**.

A constant is a special kind of variable that can never be changed. In Java, we generally denote constants with all upper case letters and underscores in-between words. (ex. constantExample becomes CONSTANT_EXAMPLE).

To create an enum, use the `enum` keyword (instead of class or interface), and separate the constants with a comma.

- Demonstrate how to make a `weekday` enum with constants for every day of the week. Show how we would create an enum and change it's value.

Let's try creating an enum inside the Bread class called `Size` that restricts the options to either `SMALL`, `MEDIUM`, or `LARGE`.

- Update the instance variable `loafSize` so that it's of type `Size`.
- Update the constructor to take a parameter of type `Size`.
- Update the code in main so that it passes a `Bread.Size` enum to the constructor.
