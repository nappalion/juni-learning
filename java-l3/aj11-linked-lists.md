### INTRODUCTION TO LINKED LISTS

A **data structure** is a way to store a collection of data elements. Arrays and ArrayLists are two examples of simple data structures. Today we'll be learning about another data structure called a linked list!

In an array, all data elements are stored **contiguously**, meaning that they're side by side in memory. This can make it difficult to insert or delete elements. For example, if you were to insert an element, you would have to shift all the succeeding elements up one to make room for the new element. If you were to delete an element, you would have to move all the succeeding elements down one to fill the empty space.

**Linked lists** are built to solve these problems. Like arrays, they also store a collection of elements, but the elements don't have to be next to each other in memory. Instead, a linked list is made up of a series of nodes that are linked together.

Each **node** contains two things: the data, and a link to the next node in the list. The **link** tells the computer where to find the next element in memory, so they don't have to be right next to each other!

### SINGLY LINKED LISTS

A **singly linked list** is only linked in one direction. That means it's kind of like a one way street or an escalator that only goes down.![singly linked list](https://static.junilearning.com/java_level_3/singlyLinkedList.png)

If we want to get a particular element, we have to start at the beginning and move forward through the list. Once we move forward we can't move back, unless we want to start all over.

The **head** is the first node in a linked list. It doesn't store any data, but it does tell us where the linked list begins.

The last node points at **null**, which means nothing. In a singly linked list there's no way to reach the last node without starting at the beginning and traversing the entire list.

### AJ11 PROJECT 1: SINGLY LINKED LIST

PROJECT LINK:<https://repl.it/@JuniLearning/AJ11-Linked-List-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ11-Linked-List?skipMigration=1>

Before doing anything else, brainstorm some of the functionalities of a linked list. What will need to make sure we include?

Take a tour of the `List` interface file. Afterwards, create **method stubs **for each of the methods in the `LinkedList` class. Make sure your code compiles, even though it won't do anything yet.

Consider what instance variables you'll need for the linked list and add them to the top of the class.

Then write the Node inner class. Explain that a Node will need to contain the data, and a reference to the next Node.

- **Instructor Note:** Explain that a reference points to an object, but isn't an object itself. Because of this, the Nodes aren't stored inside of each other, but instead point at each other.

Begin implementing the methods in the order that they're presented in the interface. It will also be helpful to override the `toString()` method to see what's inside of the linked list.

- **Instructor Note: **The `clearAll()` method might be especially difficult for the student to implement. Guide them towards solving it recursively, and walk them through the base case and recursive case.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### DOUBLY LINKED LISTS

A **doubly linked list** differs from a singly linked list because it's linked in both directions. We can move both forwards and backwards!![doubly linked list](https://static.junilearning.com/java_level_3/doublyLinkedList.png)

Along with a head, a doubly linked list has a **tail**, which is the last node in the list. The tail doesn't store any data, but it does tell us where our list ends so that we can traverse it backwards.

A doubly linked list allows us more flexibility, but it requires more memory; each node has to store two references instead of one. We have to decide which implementation is better suited for our needs.

### AJ11 PROJECT 2: DOUBLY LINKED LIST

PROJECT LINK:<https://repl.it/@JuniLearning/AJ11-Doubly-Linked-List-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ11-Doubly-Linked-List?skipMigration=1>

The `DoublyLinkedList` class is very similar to the `LinkedList` class you just wrote, so feel free to copy the bulk of it over to a new project and start making adjustments.

Make sure that the student includes a reference to the tail Node and the previous Node in the inner class.

Adjust the methods to take advantage of these new references. For example, when inserting at the end of the list, access the tail instead of traversing the entire list.

Whenever a new node is added make sure that it's linked in both directions, and that the two adjacent nodes update their links as well. This means that you'll have to update three nodes every time a node is added.

**Bonus #1:** Implement an `insertAt()` method that takes an index and a piece of data as input and inserts the data at that particular index.

**Bonus #2: **Implement a `deleteAt()` method that takes an index as input and deletes the node at that index.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
