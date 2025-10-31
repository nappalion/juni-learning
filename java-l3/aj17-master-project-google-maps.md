### INTRODUCTION TO STREET SEARCHER

**Reference: **<https://repl.it/@JuniLearning/AJ17-Street-Searcher>

The Street Searcher finds the shortest path between two different locations, and then prints the path and the total distance. It works in a very similar way to Google Maps!

First it starts by loading a file containing coordinates, locations, and distances into a weighted graph. Next, it prompts the user for a starting location and an ending location. Then, it uses Dijkstra's algorithm to find the shortest path between the two locations. Finally, it prints out the shortest path between the two points along with the total distance.

Let's use the skills you've learned in this course to create your very own Street Searcher! The project has been divided into three parts:

- Creating a weighted graph
- Loading the data
- Finding the shortest path

### AJ17 PROJECT 1: WEIGHTED GRAPH

PROJECT LINK:<https://repl.it/@JuniLearning/AJ17-Weighted-Graph-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ17-Weighted-Graph?skipMigration=1>

The weighted graph is very similar to the directed graph that your student wrote earlier. Feel free to have the student copy the code they wrote previously and adjust it so that it implements the `Network` interface correctly.

For this project, and with the rest of the projects in the module, have the student work on it as independently as possible!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ17 PROJECT 2: LOADING DATA

PROJECT LINK:<https://repl.it/@JuniLearning/AJ17-Loading-Data-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ17-Loading-Data?skipMigration=1>

Show your student the completed `Location` class. Discuss what information they will need to create a Location object.

Examine the text file with your student. Point out the four different tokens on each line. Discuss how we might go about separating the line into useful information.

- **Instructor Note: **We never formally taught file I/O in this course, but the student should have been introduced to it in the Juni Search Engine project. What they need to understand is very minimal, and shouldn't take long to explain. If needed, review how to create a file Scanner, how to get one line at a time, and how to use `split()` to split a String.

Make sure the student understands the two data structures we need to fill with the data: a HashMap and a weighted graph. The HashMap should map the name of each location to a Location object. The weighted graph should tell us how all the locations are connected, using the names of locations as vertices.

Having examined the different files and discussing different solutions, have the student create a simple outline for how they will accomplish each step. Then have them code it as independently as possible!

**Instructor Note: **Make sure that the vertices of the weighted graph are the names of locations - that means that it should be storing Strings rather than Location objects. This might seem confusing at first; however, we do this to save space, and to avoid adding many duplicate vertices. Because every object is unique from every other object, (even if they contain the same data), it's difficult to avoid adding duplicates.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ17 PROJECT 3: FINDING SHORTEST PATHS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ17-Street-Searcher?skipMigration=1>

The student can implement Dijkstra's algorithm with a priority queue like they did previously. If they get stuck, refer them to their previous project.

They should also use their Location objects in their queue. Each object has a `distance` variable to keep track of the total distance from the source, as well as a `previous` variable that contains a reference to the previous Location in the SPT.

Printing the results will likely require recursion. If the student gets stuck, remind them to consider the base case and recursive case.

Once the student gets their algorithm working, polish the UI and suggest any extra exception handling. Also suggest using a `while(true)` loop so that the program prompts the user for locations forever.

**Instructor Note:** The solution has the code for the shortest path in a separate file named `Pathfinder`, however the student can choose to keep all the code in the main file if they'd like.

**Instructor Note:** There is no starter code provided for this project, the student should use their solution to the previous project as the starter code since this project builds off of the previous project. If your student doesn't have a functional solution to [Loading Data ](https://replit.com/@JuniLearning/AJ17-Loading-Data), please work with them to come up with an accurate solution before starting this project.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
