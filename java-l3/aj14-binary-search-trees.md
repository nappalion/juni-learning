### TREES

**Instructor Note:** At this point we're speaking about trees in a general sense, so make sure to show examples of more than just binary search trees.

Up until this point we've only discussed linear data structures. In computer science, a **tree** is a non-linear data structure in which nodes are organized in a hierarchy. This means that there are multiple levels in which nodes can be arranged.\
![tree](https://static.junilearning.com/java_level_3/tree.png)

Before we learn how to create a tree, we need to define some basic terminology. Draw a simple tree (or show the diagram above) and point out the different features as you describe them.

A **node** is an object that stores data, and an **edge** is a connection between two nodes.

When two nodes are connected, the node on top is called the **parent** and the node beneath it is called the **child**.

Most nodes have ancestors and descendants. An **ancestor** is a node that can be reached by traversing up the tree through the node's parent. A **descendent** is a node that can be reached by traversing down the tree through a node's child.

The **degree** of a node is the number of children that it has.

The **root** is the node at the top of the tree. It's the only node without a parent and is also the prime ancestor.

A **leaf** is a node at the very bottom of the tree which doesn't have any children.

The **height** of a tree is defined as the number of nodes from the root to the furthest leaf. It can also be defined as the number of edges from the root to the furthest leaf.

A **subtree** is any tree created from another tree, where the root of the subtree is one of the nodes in the original tree.

### BINARY SEARCH TREES

**Reference Code**: <https://repl.it/@JuniLearning/AJ14-BST>

A **binary search tree (BST)** is an ordered tree in which every node has a maximum of two children. The fact that it's ordered means that given a parent, everything in the left subtree is less than the parent and everything in the right subtree is greater than the parent.

BST's generally don't have duplicate values, but if they're allowed, the BST should be consistent and place them in the same subtree (left or right) every time.

A BST employs the following basic operations:

- **Find** - continuously compares the value to a given root of a subtree & recurses on either side of the tree depending on if the key is bigger or smaller than the root value. The search ends if the value is found or if a leaf node is reached before it is found.
- **Insert** - searches down the tree to find the correct spot for the value to be inserted & inserts the value as a child node.
- **Remove** - first finds the node to remove & moves the appropriate child up to take its place. If the node to be removed has two children, replaces the largest value in the left subtree with the smallest value in the right subtree, then removes the node.

BSTs are commonly used to implement ordered maps (such as the Java TreeMap). For maps to be efficient, they need to be able to look up keys very quickly. Binary search trees allow us to look up items quickly while still maintaining a sorted order.

### BST PRACTICE PROBLEMS

**Instructor Note: **Each diagram shows the setup and solution for the problem. Draw the setup and have the student make changes each time you add or delete a node. At the end, compare the student's tree to the solution.

To add a new node, start at the root and traverse down the tree until you find the correct location. Traverse left if the number is less than the current node, and right if the number is greater. When you can't traverse any further, insert the new node.

Deleting a node is more difficult. If the deleted node doesn't have any children, you can simply delete it. If it has 1 child, it must be replaced with that child. If it has 2 children it must be replaced by the in-order predecessor.

The **in-order predecessor** is the next biggest number, or in other words, the number that comes before the deleted number when the numbers are sorted. When you replace the number with the in-order predecessor, make sure to delete the in-order predecessor so that you don't include the same number twice!

| Add 6, 8, 2, 7, 10 | Add 25, 35, 17, 4, 19 |
| ![problem 1](https://static.junilearning.com/java_level_3/BST1.png) | ![problem 2](https://static.junilearning.com/java_level_3/BST2.png) |

| Delete 40, 48, 30, 45, 56 | Delete 82, 60, 50, 32, 30 |
| ![problem 3](https://static.junilearning.com/java_level_3/BST3.png) | ![problem 4](https://static.junilearning.com/java_level_3/BST4.png) |

### AJ14 PROJECT 1: BST BASIC IMPLEMENTATION

PROJECT LINK:<https://repl.it/@JuniLearning/AJ14-BST-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ14-Basic-BST?skipMigration=1>

**Instructor Note:** The binary search tree has been divided into three separate projects. Each solution reflects what should be completed by the end of each project. For this project, ignore the `clear()` and `remove()`methods as they'll be implemented later.

Write the Node inner class. Make sure to store the data and a reference to a left and right child. Then create any necessary instance variables for the BST.

Write method stubs for all the methods defined in the interface. Make sure the code compiles (even though it won't do anything yet). Then begin implementing the methods in the order they are declared.

The `insert()` and `has()` methods can be solved either recursively or iteratively. If the student chooses to solve them recursively, write another method that has the correct parameters and return type. Then call the recursive method in the overridden method.

Remind the student that our implementation doesn't allow for duplicates. Help them throw an `IllegalArgumentException` if the same integer is added more than once.

**Instructor Note:** Remember that in Java, all variables are passed by value. This is especially important to remember when writing recursive methods that traverse the tree. A common mistake is to assign a Node parameter a different reference when inserting or deleting from a tree. This will update the local copy of the reference, but not the actual reference stored in the tree. Be careful to avoid this!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### DEPTH FIRST SEARCH

In order to test our tree, we'll need to print it out. This will require us to traverse the tree using **depth first search (DFS)**. Depth first search is a recursive algorithm that visits every node in the tree. It works by always traveling deeper down the tree if possible. If it can't go deeper (because it's reached a leaf node) it backtracks until it can again. It repeats this process until it's visited every node in the tree.

- Draw a simple binary search tree (or use one from earlier), and show how we would use DFS to traverse the tree.

While completing DFS on a binary search tree, there are three different ways that the nodes can be printed:

**Preorder traversal** prints the node before either of it's two children: the node, then the left child, then the right child.

**Inorder traversal** prints the node in the middle of it's two children: the left child, then the node, then the right child.

**Postorder traversal** prints the node after it's two children: the left child, then the right child, then the node.

Using the example that you drew earlier, write out the result of each of the traversals. Help the student see the difference between the different traversals.

**Instructor Note:** Emphasize that each of the traversals uses the same DFS algorithm and follows the same path through the tree. The only difference is the order in which they are printed out.

### AJ14 PROJECT 2: BST TRAVERSALS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ14-BST-Traversals?skipMigration=1>

Make sure your student understands the difference between preorder, inorder, and postorder traversal before beginning.

Work with the student to implement one of the methods. Once one of the methods is finished, it should be easy to adjust for the others. Make sure to print out the traversals side by side and confirm that they're working properly.

Use the `inorder()` method to override the `toString()` method.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ14 PROJECT 3: BST CLEAR AND REMOVE

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ14-BST?skipMigration=1>

Begin by implementing the `clear()` method. Recursively replace every node in the tree with null.

For the `remove()` method, help the student traverse through the tree to find the Node that needs to be replaced. If the value doesn't exist in the tree, help the student throw an `IllegalArgumentException`.

Finding the replacement for the deleted Node is the most difficult part. For 0 children, replace it with null. For 1 child, replace it with that child. With 2 children replace it with the in-order predecessor.

After finding the value of the in-order predecessor, don't forget to remove it from the left subtree using the `remove()` method. Since we're replacing the deleted Node with this value, we don't want it to show up twice in the tree!

Make sure that the replacement Node has the same left and right children as the deleted Node.

Test your `clear()` and `remove()` methods in the main file. Print the tree before and after deletion, and check to make sure that the size is accurate.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
