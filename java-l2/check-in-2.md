### CHECK-IN #2: INHERITANCE

**Inheritance-1**: What is a subclass? Give an example of a superclass and subclass. Why do we use subclasses in Java?

**Inheritance-setup**: We have been given an `HourClock` class that creates an `HourClock` object. An `HourClock` object can keep track of the current hour and display it in a nice format. Let's investigate the `HourClock` class.

- **Instructor Note**: Have the student read sections of code out loud. Make sure that the student can answer these questions: What are the two instance variables and what are they for? What does the `tick` method do? What does the `displayTime` method do?
- **Instructor Note**: If you think your student could benefit from a review on basic class and object concepts, feel free to implement the `HourClock` class from scratch.

**Inheritance-setup**: In the main method, create two `HourClock` objects. One clock should be in military time and the other clock should be normal.

**Inheritance-setup**: Call the `displayTime` method of the normal clock. What happens? Then call the `tick` method and display the time again. What happens to the time? Tick the clock and display the time 20 times in a loop. When the time gets to 12:00 what happens? Repeat this process with the military time clock.

**Inheritance-setup**: We have been provided a class definition and one instance variable for the `RomanClock` class. A Roman clock always has 12 hours but uses different symbols to represent the time instead of the numbers from 1-12. The symbols have been given to us in the `romanNumerals` array.

- **Instructor Note**: You may need to explain Roman numerals to your student (they just need to understand the concept, not necessarily know any Roman Numerals). Feel free to show your student the finished project.

**Inheritance-2**: The `RomanClock` should be a subclass of the `HourClock`. What do we need to add to the class definition of the `RomanClock` to indicate that it is a subclass of the `HourClock`?

**Inheritance-3**: What variables, if any, do we need to construct a `RomanClock`? Write the constructor for the `RomanClock` object. Don't forget to call the parent constructor to set the `isMilitary` variable.

- **Instructor Note**: Does the student know how to use `super()` to initialize the `isMilitary` variable of the superclass to `false`?

**Inheritance-4,5**: What does it mean to override a method? Override the `displayTime` method, so that instead of printing out the hour as a regular number from 1-12, we will display the time as a Roman numeral.

- **Hint**: We will somehow need to use the `RomanNumerals` array and the `hour`variable from the superclass.
- **Instructor Note**: The `hour` variable is private to the subclass. Does the student know how to access it?

### CHECK-IN #2: THREADING

**Threading-1**: What is a thread in Java? Why do we use them? What two methods do we need in order to use a thread in our class?

**Threading-2,3,4**: We are going to use a thread to make our `HourClock` keep track of the time on its own. We will make it increase the `hour` and display the time once per second. Go ahead and add any variables, method headers, or other additions that we need to use threads. Do **not** define the methods yet.

- **Instructor Note**: Here, we are looking for the student to add the `Thread`instance variable, the `run` and `start` methods, and the `implements runnable` phrase.

**Threading-4**: Write the code for the `start` method.

- **Hint**: We need to initialize the `thread` variable and then start it.

**Threading-4**: Write the code for the `run` method. We want the thread to display the time and increase the time forever.

**Threading-5**: We want the clock to increase the hour and display the time once per second, so add a line of code in your `run` method that makes the clock wait for 1 second each time the loop runs.

### CHECK-IN #2: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/JM-Check-in-2-Additional-Project?skipMigration=1>

Write a `MinuteClock` class. This improved clock will keep track of the minute as well as the hour. Define the `MinuteClock` class which is a subclass of the `HourClock` class.

Add an instance variable for the minute. Next, define the constructor of the `MinuteClock` which should take in a value for the `isMilitary` variable, and set the minute to 0. Define a getter for the minute.

Override the `displayTime` method to display time in the form "Time: 6:30", where the 6 is the hour and the 30 is the current minute. You may need to use a conditional to check when the time is less than 10. Make sure that when the time is less than 10, it still gets displayed correctly; for example, display "Time: 6:05" instead of "6:5".

Finally, override the `tick` method to increase the minute instead of the hour. Note that when the minute gets to 59 it needs to reset back to zero and the hour needs to increase by one.

The student can implement the MinuteClock class in the same repl that they have been working in.

In order to greatly simplify the code for the `tick` method, consider showing your student how we can call `super.tick()` to increase the hour. This is a good opportunity to generally explain how we can call the super version of overridden methods.

With an advanced student, you may decide to introduce `Integer.toString`, `String.format`, or inline conditionals to improve the `displayTime` method. See the comments in the `displayTime` method in the solution for different implementations.
