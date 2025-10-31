### CHECK-IN #3: SUSTAINABLE PROGRAMMING

**Sustainable-1,2:** What is a nested class? What are the two main types of nested classes? What are their major differences?

**Sustainable-3:** Write a static nested class called `Riddle` that stores a riddle and an answer. Instantiate the class and print out the riddle and the answer in the main method.

- **Bonus:** Why would it be more difficult to use an inner class? What does an inner class require to be instantiated? (Sample Answer: We would have to instantiate the outer class before instantiating the inner one. )

**Sustainable-4:** What are generics? Why are they useful?

**Sustainable-5:** Complete the generic class `Triple` that stores objects of three generic types. Write a constructor and a `toString()` method. Then instantiate your class in the main method to test it.

**Sustainable-6:** What is an exception? What happens when an exception is thrown?

**Sustainable-7,8:** Write a simple `FalseAlarmException` class. Then throw a `FalseAlarmException` between setting `state` and printing it out. Finally, catch the exception with a try-catch block.

**Sustainable-9:** Say we're trying to get user input with a scanner. If a user types a string when the scanner is expecting an integer, an exception will be thrown and the program will end. Modify the code below so that the program asks for a number until it receives one. Note: Once an exception is thrown you will need to clear the scanner of input by calling `scanner.nextLine();`

### CHECK-IN #3: LINKED LISTS

**LinkedList-1:** What is a singly-linked list? Compared to an ArrayList, what advantages and disadvantages does it have?

**LinkedList-2:** Without looking at any previous code, complete the `Node`inner class that has been provided in the starter code. When you're finished, compare it to what you wrote previously.

**LinkedList-3:** Let's extend our `LinkedList` class. Copy your class into this project. Then write an `indexOf()` method that takes in an item and returns the index of the item in the list. Return `-1` if the item doesn't exist in the list.

**LinkedList-3:** Create a `LinkedList` that contains at least 5 different strings. Test your method by looking up strings that do and don't exist in the list!

**LinkedList-4:** What is a doubly linked list? Compared to a singly linked-list, what advantages and disadvantages does it have?

**LinkedList-5:** Modify the `Node` inner class so that it could be used in a doubly linked list. When you're finished, compare it to what you wrote previously.

**LinkedList-6:** Let's extend our `DoublyLinkedList` class. Copy your class into this project. Then write a `remove()` method that takes in an item and removes it from the doubly-linked list. Return `true` if an item is removed, and `false` if the item isn't in the list.

**LinkedList-6:** Create a `DoublyLinkedList` of integers from 0-10. Test your method by printing the list and the length of the list before and after the deletion.

### CHECK-IN #3: STACKS

**Stacks-1:** What is a stack? What operations does it have? What does it mean to be LIFO?

**Stacks-2,3:** Push every letter of the word "toad" onto a stack. Pop from the stack until it only contains the word "to".

- **Instructor Note:** We won't be able to use our implementation of a stack because it's limited to storing integers. Suggest for the student to use their`DoublyLinkedList` as a stack, or quickly show them how to use the Java implementation provided in the starter code.

**Stacks-4:** What data structures can be used to implement a stack?

**Stacks-5:** Write a method that takes in a string of key presses and returns the word that the key presses produce. A "#" in the string of key presses represents hitting the backspace button.

### CHECK-IN #3: QUEUES

**Queue-1:** What is a queue? What operations does it have? What does it mean to be FIFO?

**Queue-2:** Create a queue. Enqueue the following five colors, in this order: "green", "blue", "red", "orange", "yellow".

- **Instructor Note:** We won't be able to use our implementation of a queue because it's limited to storing integers. Suggest for the student to use their`DoublyLinkedList` as a queue, or have them use the Java `Queue` interface, implemented with a `LinkedList`

**Queue-2,3:** Deque and enqueue until the colors are arranged in rainbow order: "red", "orange", "yellow", "green", "blue".

**Queue-4:** What data structures can be used to implement a queue?

**Queue-5:** What is a priority queue? How is it different from a queue?

**Queue-6,7:** Use a priority queue to create a sorted list of 10 random numbers. Then dequeue and print every item in the queue!

**Queue-8:** Can you think of some situations when queues may be useful?

### CHECK-IN #3: MAPS

**Map-1:** What is a map?

**Map-2:** Henry wants to create a map that pairs his friend's names with their ages. Combine the two parallel lists into a map!

**Map-3,4:** Iterate through the map and print out each name and age on a separate line.

**Map-5:** Check if Henry's friend "Kyle" is in the map. If he is, print "Kyle is on the map!". If he's not, add him to the map. Kyle is 22 years old.

**Map-6:** Henry has a second friend named Joe, but he's 21 years old. Add this second Joe to the map.

**Map-6:** Now that you've added the second Joe, print the map. What do you notice? Why is this the case?

**Map-7:** Can you think of some other situations when maps may be useful?

### CHECK-IN #3: ADDITIONAL PRACTICE PROJECT

PROJECT LINK:<https://repl.it/@JuniLearning/AJ-Check-In-3-Additional-Practice-Project-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ-Check-In-3-Additional-Practice-Project?skipMigration=1>

You are given a queue that is filled with a variety of names. Use a stack to reverse the contents of the queue, and use a priority queue to sort them alphabetically. Print the queue after each transformation.

**Instructor Note:** It may be helpful to show the student how to use the Java implementations of `Stack` and `PriorityQueue`, or direct them to the Java API to use as a reference.
