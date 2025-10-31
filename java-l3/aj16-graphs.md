### GRAPHS

**Instructor Note:** Visit this site for some useful visuals: <https://graphonline.ru/en/>

**Graphs** are a collection of vertices and edges. **Vertices** are points and **edges**are the lines that connect the points together.\
![graphs](https://static.junilearning.com/java_level_3/graphs.png)

This might sound similar to a tree! This is because a tree is a special kind of graph. Every tree is a graph, but not every graph is a tree.

Unlike trees, graphs don't need to have a root node, and a vertex can have more than one incoming edge. This allows graphs to have **circuits**, where you can return to the same vertex over and over again.

Graphs can either be directed or undirected:\
![directed and undirected graphs](https://static.junilearning.com/java_level_3/directedUndirected.png)

A **directed graph** has edges that point in one direction. Edges are usually represented by arrows pointing in the direction the graph can be traversed.

An **undirected graph** has edges that are bidirectional, meaning that the graph can be traversed in either direction. The absence of an arrow tells us that the graph is undirected.

A **path** is a sequence of edges that connects a sequence of vertices.

A vertex is **adjacent** to another vertex when they are connected by a single edge.

The **degree** of a vertex is the number of edges it's connected to. In a directed graph, you can specify a vertex's indegree (the number of incoming edges) and outdegree (the number of outgoing edges).

A **weighted graph** associates a **weight**, or numerical value, to each edge. This can help us compare paths and determine which one best suits our needs. For example, the weight of a graph could represent distance, cost, or value. Then we could find the path that gives us the shortest distance, the cheapest cost, or the greatest value.\
![weighted graph](https://static.junilearning.com/java_level_3/weightedGraph.png)

### REPRESENTING A GRAPH

Graphs are easy to draw, but we need a way to represent them in a computer. An adjacency list, adjacency matrix, and incidence list are all ways to represent a graph.\
![graph](https://static.junilearning.com/java_level_3/graphExample.png) ![graph representations](https://static.junilearning.com/java_level_3/representationExample.png)

An **adjacency list** lists the vertices that are adjacent to a given vertex. For example, in the previous example B,C, and D were all adjacent to A.

- Brainstorm how we can store an adjacency list. Help your student understand how we could use a map: the keys would be vertices, and the values would be lists of vertices!

An **adjacency matrix** is a square matrix in which each little square shows whether two vertices are adjacent. Each row and column represents a unique vertex in the graph. The square where a row and column intersect displays whether the two vertices are adjacent or not. A "1" signifies that they are adjacent, and a "0" signifies that they are not.

- Run through some examples with your student. For example, to find which vertices are adjacent to B, find the row labeled B, and then search for intersecting columns that are labeled 1. In this case, the A and D columns are listed as 1, so A and D are adjacent to B.
- Brainstorm how we can store an adjacency matrix. Help your student understand how we could use a two dimensional array!
- **Instructor Note:** It's helpful to note that in a weighted graph, "1" is replaced with the weight of the edge connecting the two vertices.

Explain that a **symmetric matrix** is a matrix in which everything on the left of the diagonal is reflected on the right.

- Ask the student, "Why do you think all undirected graphs are symmetric? Why can directed graphs be unsymmetrical?"

An **incidence list** is similar to an adjacency list, but it lists the edges that are adjacent to a vertex rather than the vertices. This can be especially helpful when dealing with weighted graphs.

- Brainstorm how we can store an incidence list. Help your student understand how we can use a map: the keys would be vertices, and the values would be lists of edges!

### AJ16 PROJECT 1: BASIC GRAPH IMPLEMENTATION

PROJECT LINK:<https://repl.it/@JuniLearning/AJ16-Simple-Graph-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ16-Simple-Graph?skipMigration=1>

Create a simple graph using a HashMap! The keys will be vertices, and the values will be adjacency lists. Remind the student that an adjacency list is a list of all the vertices that a given vertex is adjacent to.

Write method stubs for each method in `GraphInterface`. Make sure the code compiles (even though it won't do anything yet!). Then implement the methods in the order that they are declared.

Make sure that the student checks for duplicates before creating a new vertex.

When adding a new edge, add the two vertices if they don't already exist.

Help the student write a `toString()` method that returns the contents of the HashMap. Then test your graph in the main file!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### DIJKSTRA'S SHORTEST PATH ALGORITHM

**Instructor Note:** This site provides a useful visual for understanding this algorithm: <https://www.programiz.com/dsa/dijkstra-algorithm>

**Dijkstra's algorithm** is useful for finding the shortest path between two vertices. The algorithm is used for weighted graphs that are directed or undirected, but that have all positive weights.

To set up the algorithm, pick a vertex to be the **source**. The source is the starting point, and the vertex that we'll be measuring all the other vertices against.

Every vertex is labeled with a distance. In the end, the distance will tell us how far each vertex is from the source. However, we don't know what this is in the beginning, so we set each distance to the default value of infinity. (When we implement this, we use `Integer.MAX_VALUE` to represent infinity).

Finally, we set the distance of the source to 0. Obviously you can't get closer to the source than the source itself!

Now that we've finished the setup, we can finally begin the algorithm:

1.  Select the vertex with the shortest distance from the source.
2.  Mark the vertex as visited.
3.  For each of the vertex's neighbors, calculate the shortest distance from the source (assuming you travel through the current vertex). If the neighbor's calculated distance is less than its current distance, replace it.
4.  Repeat steps 1-3 until all the vertices have been visited.

In the end, every vertex should be correctly labeled with their total distance from the source!

One of the best ways to implement Dijkstra's algorithm is to use a priority queue. If every vertex is added to a priority queue, it can sort the vertices by their distance from the source, from least to greatest. By doing this, we can easily get the next smallest vertex by dequeuing. Once a vertex is dequeued, we consider it visited; in order to visit every vertex, we need to repeat until the priority queue is empty!

Sometimes Dijkstra's algorithm is modified in order to create a **shortest path tree (SPT)**. A shortest path tree only shows the shortest path to each vertex in the graph. The root of the tree is the source. One way to create a shortest path tree is to have each vertex store a pointer to it's parent, or the previous vertex in the tree. That way we can pick any vertex in the graph and follow the previous pointers back to the source.

### AJ16 PROJECT 2: DIJKSTRA'S SHORTEST PATH

PROJECT LINK:<https://repl.it/@JuniLearning/AJ16-Dijkstras-Shortest-Path-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ16-Dijkstras-Shortest-Path?skipMigration=1>

Show the student the solution and look through the starter files. Note that the Vertex class is fully completed and includes a `toString()` method for printing and a `compareTo()` method for sorting vertices by distance.

Help the student convert the adjacency matrix into a list of Vertex objects. Set the distance of each vertex to infinity (`Integer.MAX_VALUE`) and the distance of the source to 0. Then add each vertex to a priority queue representing unvisited vertices.

Use Dijkstra's algorithm to label each vertex with the correct distance and reference to the previous vertex in the tree.

First, dequeue to get the smallest, unvisited vertex. Now that it's removed from the queue, we also know that it's been visited.

Then, update the distances of it's neighbor's if necessary. For each neighbor, calculate the shortest distance through the current vertex. If the calculated distance is less than the current distance, replace the current distance with the calculated distance. If this occurs, set the neighbor's `previous`reference to the current vertex. Also remove and add the neighbor from the priority queue in order to update it's priority.

Repeat this process until the priority queue is empty! Then print the results!

Try drawing different graphs and then changing the adjacency matrix to reflect what was drawn. See if your student can predict what will be printed out and then confirm that the algorithm is working correctly.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
