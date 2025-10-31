### PRIORITY QUEUES

**Instructor Note:** In this module, we won't be implementing the data structures we'll be learning about. Instead, we'll learn what they are and how to use the Java implementation.

In this section we're going to revisit queues. Can you tell me what a queue is and what some it's properties are?

A **priority queue** is similar to a queue, but the items are sorted by priority. The highest priority items are at the front and the lowest priority items are at the back. It has the following characteristics:

- Every element has a priority.
- An element with high priority is dequeued before an element with low priority.
- If two elements have the same priority, they are served according to their order in the queue

Other than sorting the elements by priority, a priority queue works the same way that a regular queue does. We dequeue from the front and enqueue to the back.

- Discuss when it might be helpful to use a priority queue instead of queue.

A priority queue is implemented with something called a **binary heap**. A heap is a type of tree data structure, in which items are organized in a hierarchy with multiple levels.

In a **min-heap**, the smallest value is at the top of the tree, and every succeeding level has bigger items. In a **max-heap**, the largest value is at the top of the tree, and every succeeding level has smaller items.

### USING A JAVA PRIORITY QUEUE

**Reference Code**: <https://repl.it/@JuniLearning/AM13-Priority-Queue>

**Instructor Note: **Instead of implementing a priority queue ourselves, walk through the reference code to show how we can use the Java implementation. It may be helpful to read the Java API ahead of time: <https://docs.oracle.com/javase/7/docs/api/java/util/PriorityQueue.html>

By default, the Java priority queue orders elements according to their **natural ordering**. Natural ordering is specified by all objects that implement the `Comparable` interface. We can order elements a different way by passing a Comparator object to the priority queue constructor.

In this implementation, the smallest element has the highest priority. For example, if given the numbers 5, 7, 3, the priority queue would order them to be 3, 5, 7. The number 3 would have the highest priority because it is the smallest.

1.  Begin by showing how we can create an empty priority queue.
2.  Show the student how to add items to the queue using the `add()`method. Alternatively, you can use the `offer()` method that's unique to queues.
3.  Show the student how the `peek()` method accesses the top item without removing it.
4.  Show how we can print the entire queue with an iterator. Also explain that the iterator doesn't give us the elements in any particular order (not in order of priority).
5.  Show how to remove the first element with the `poll()` method.
6.  Show how to remove any element in the queue, regardless of position with the `remove()` method.
7.  Demonstrate how to use the `contains()` method.
8.  Demonstrate how to convert the queue into an array with the `toArray()` method.

### AJ13 PROJECT 1: CLASS RANK

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ13-Class-Rank?skipMigration=1>

Write a simple `Student` class that stores a student's name and GPA.

Then write a `StudentComparator` class that implements the `Comparator` interface and compares Student objects. Override the `compare()` method to compare two students by their GPA.

You may need to remind the student that the `compare()` method returns an integer. Returning a negative number indicates that the first object was less than the second, and returning a positive number indicates that the first was greater than the second. Returning 0 means that they're equal.

Since the PriorityQueue gives higher priority to smaller objects, and we want to sort GPA from biggest to smallest, make sure to return a negative number when the first student's GPA is greater than the second.

Create a PriorityQueue using the comparator you just created. Create three new students, and add them to the queue. Finally, poll from the queue until it's empty, printing the name of each student as you go.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### MAPS

In computer science, a **map** is a collection of key, value pairs. Maps get their name from the fact that keys are mapped to values, meaning that they're linked together. In a map, we look up a key to get a value.

This might sound familiar if you've already taken Python Level 2 or 3 - a map is like a dictionary in Python!

**Keys** are what we use to look up a value. Keys must be unique and immutable, meaning that they can't be changed after they're created.

**Values** are what we get when we look up a key. Keys can only be mapped to one value. However, a value can be of any type/data structure, including data structures composed of multiple elements!

These are the core operations for any Map implementation:

- **Insert:** Inserts a key, value pair into the map.
- **Has:** returns true if the map contains the provided key, false otherwise.
- **Get:** returns the value associated with the provided key.
- **Put:** updates the value associated with the given key with the new value.
- **Remove:** removes identified key from the map and returns the value associated with the removed key.
- **Size:** returns the size of the map (number of keys).

Can you think of some situations where a map data structure might be useful? (ex. contact list, language dictionary, inventory list, etc.)

Maps can either be ordered or unordered. Ordered maps are often implemented with a **binary search tree**. Unordered maps are often implemented with a **hash table**. We'll be learning more about these data structures in the future!

### USING A JAVA MAP

**Reference: **<https://repl.it/@JuniLearning/AJ13-Maps>

**Instructor Note: **Instead of implementing a map ourselves, walk through the reference code to show how we can use the Java implementation. It may be helpful to read the Java API ahead of time: <https://docs.oracle.com/en/java/javase/14/docs/api/java.base/java/util/Map.html>

In Java, the Map interface that has two main implementations: the TreeMap and the HashMap. The TreeMap is ordered and implemented with a binary search tree. The HashMap is unordered, and implemented with a hashtable. The HashMap is generally faster than the TreeMap, so we should use it unless we need our Map to be ordered.

1.  Show the student how to create a map.
2.  Demonstrate how to put something in the map.
3.  Explain how to get a value using a key.
4.  Demonstrate how to use the `containsKey()` method to determine if a key is in the map.
5.  Explain how to remove a key value pair.
6.  Show how to use a for-loop to iterate through the `keySet`.
7.  Show how to use a for-loop to iterate through the `values`.

### AJ13 PROJECT 2: LETTER FREQUENCIES

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ13-Letter-Frequencies?skipMigration=1>

Use a Scanner to get a sentence from the user. Then create a map to store the letters and frequencies.

Fill the map with all the letters from the sentence. It's helpful to convert each character to lowercase if possible, and to ignore spaces. Check to see if a key already exists. If it does, increment it's value. If it does not, create a new key-value pair.

Using a for-each loop, print the contents of the map. Have each entry appear on a separate line.

Using another for-each loop, find the character that has the highest frequency and print the result.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
