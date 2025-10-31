### JM2 PROJECT 1: PERSON CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM2-Person-Class?skipMigration=1>

Let's practice by creating another class. Create a Person class with the following instance variables: name, age, and grade.

Create a constructor and a toString method for your class.

In your `main()` method, create two instances of the Person class.

Create and use at least one setter method (for example, a `hasBirthday()` method to increase the age by one year).

Create and use at least one getter method (for example, a `getAge()` method to print out the new age).

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### OVERLOADED CONSTRUCTORS

What if we want to create a Person but we don't know something about them yet, like their grade? We can use **overloaded constructors** allow instances of an object to be created with only some (not all) of the instance variables as inputs. The computer picks which constructor to use based on the input parameters.

Have the student create another constructor where the grade is not taken is an input. Note that we still name the constructor after the name of the class. Then, create an instance of a Person using this constructor and print it out. Why is the grade set to 0?

You can even create a constructor with no inputs. Have the student try doing this and printing out the resulting object. If we don't want the name to be `null`, then in the constructor you can set the name to an empty string.

### JM2 PROJECT 2: BOOK CLASS

SOLUTION LINK :<https://repl.it/@JuniLearning/JM2-Book-Class?skipMigration=1>

Create a Book class with the following instance variables: title, author, and pageNum (to indicate the number of pages that have been read).

Create two constructor methods: one that takes in all 3 parameters, and one that only takes in the title and author (for books we haven't started reading yet).

Create getter methods for the title and the author, and a setter method for changing the pageNum by a specified amount.

Create a toString method that prints out all of the information about the Book.

Create two Book objects, representing your favorite books. One of them should be a Book we haven't started reading yet. Print out the Book, update the pageNum, and then print it out again.

When your student finishes their project, have them make a **Recording Studio Video**where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### COMPARISON METHODS

Create a method called `hasSameAuthor()` that takes in another Book object and returns true if the books have the same author and false if not. Test out this method. Make sure the student understands that when we call `b1.hasSameAuthor(b2)`, `b1`is the object that this method is being called on, and `b2` is the input parameter. Thus, in our class, the instance variables belong to `b1` and we have to use `b2.getAuthor()` to get information about `b2`.

Create a method called `isSameBook()` that takes in another Book object and returns true if the books have the same author and title.
