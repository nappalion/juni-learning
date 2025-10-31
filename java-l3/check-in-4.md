### CHECK-IN #4: BINARY SEARCH TREES

**BST-1:** What is a Binary Search Tree (BST)? How are nodes ordered in the tree?

**BST-2:** Define the terms listed in the starter code!

**BST-3:** The next few questions will require you to interpret or modify different images of binary search trees. Describe the process of depth-first search. Then write out the pre-order, in-order, and post-order traversals for the following tree:\
![graph](https://static.junilearning.com/java_level_3/bst3.png)

**BST-4:** Insert the following nodes into the given tree: 20,4,11,14\
![graph](https://static.junilearning.com/java_level_3/bst4.png)

**BST-5,6:** Delete the following nodes from the given tree: 80, 45, 10, 20, 60, 55\
![graph](https://static.junilearning.com/java_level_3/bst5.png)

**BST-7:** What are BST's commonly used for? Why are they useful?

### CHECK-IN #4: HASH TABLES

**HashTables-1:** What is a hash table? How does it work?

**HashTables-2:** Complete the `hash()` function given the key and the size of the table.

**HashTables-3:** What is a load factor? Calculate the load factors for the following tables:

- 1543 slots, 695 nodes
- 700,001 slots 420,000 nodes
- 193 slots, 98 nodes\
  **Bonus:** Assuming that the table is rehashed when the load factor is greater than 0.5, which tables would need to be rehashed?

**HashTables-4:** Separate chaining and open addressing are two different ways to deal with collisions. Describe how both of these strategies work.

**HashTables-5:** What is a hash table's greatest strength? When are they useful?

### CHECK-IN #4: GRAPHS

**Graph-1:** What is a graph? Draw an example to help explain.

**Graph-2:** Define the terms listed in the starter code!

**Graph-3:** The next few questions will require you to interpret or modify different images of graphs. Create an adjacency list from the following graph:\
![graph](https://static.junilearning.com/java_level_3/graph3.png)

**Graph-4:** Create an adjacency matrix from the following graph:![graph](https://static.junilearning.com/java_level_3/graph4.png)

**Graph-5:** If you had 10,000 vertices and only 100 edges, would it better to represent the graph with an adjacency list or a matrix? What about if you had 100 vertices and 10,000 edges? Why?

**Graph-6:** What is Dijkstra's algorithm? Write high level pseudocode describing what the algorithm does.

**Graph-7:** What kinds of problems can be solved with graphs?

### CHECK-IN #4: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ-Check-In-4-Additional-Practice-Project?skipMigration=1>

Breadth-first search is a different way to iterate through the nodes in a tree. It starts at the root and then visits the nodes one level at a time, from left to right. Extend your `BST` class by adding a `BFS()` method that prints each node in the tree using breath-first search.

**Hint:** An easy way to implement breadth-first search is to put the root node in a queue. Every time you dequeue a node from the front of the queue, add both of it's children to the end. Then continue this process until the queue is empty.
