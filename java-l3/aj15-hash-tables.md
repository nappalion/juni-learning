### HASH TABLES

A **hash table** is a data structure that's used to implement a map, which stores key-value pairs. Hash tables are popular because they're extremely fast at looking up information. Ideally, they can look up a key in O(1) or constant time.

A hash table begins as an empty array. We often call each item in the array a **bucket** or a **slot**.

In order to add a key-value pair, we use a **hash function** to convert the key into an index (or **hash code**). Then we use the hash code to locate the correct slot, and add the pair.

A key should always generate the same hashcode. That way we always locate the same slot whenever we want to get, set, add, or delete.

Ideally, every hashcode should also be unique. This would prevent us from trying to add two different pairs into the same slot. However, we'll see that this isn't always possible to avoid.

Operations of a hash table include the following:

- **Insert:** Inserts a key, value pair into the map.
- **Has:** returns true if the map contains the provided key, false otherwise.
- **Get:** returns the value associated with the provided key.
- **Put:** Inserts a key, value pair into the map if the key doesn't already exist, or, it updates the value associated with the given key with the new value.
- **Remove:** removes identified key from the map and returns the value associated with the removed key.
- **Size:** returns the size of the map (number of keys).

### WRITING A HASH FUNCTION

Java has a built-in `hashCode()` method for all object types, and it generally works for most cases. However, sometimes it's useful to write your own. When writing your own hash function, keep in mind the following guidelines:

- It should always return the same hash code for the same object.
- If two objects are equivalent, it should return the same hash code for both.
- If two objects are not equivalent, it should (ideally) return different hash codes.

Additionally, there are many different methods for generating a hash code. One of the most common is a **polynomial combination**. This method works best for objects that consist of many different components (for example, a String object consists of many different chars).

For a polynomial combination, add the built-in hashcode of each component one at a time. Each time you add a component, multiply the accumulated value by an odd prime number (usually 31).

Hash codes can easily become huge numbers that aren't valid indices in the array. To fix this, we often need to **compress** the hash code to a range within the bounds of the array.

The simplest way to compress involves the mod operator (%). Simply write `hashCode % array.length`. To avoid more collisions, make the size of your array a prime number.

### DEALING WITH COLLISIONS

**Reference:** <https://repl.it/@JuniLearning/AJ15-Open-Addressing-Reference>

A **collision** occurs when two different objects generate the same hash code, meaning that they both lay claim to the same slot in the table.

Even though we try to avoid them, collisions are inevitable, so we need a way to deal with them. The two best strategies are separate chaining and open-addressing.

**Separate chaining** allows multiple key-value pairs to be stored in the same slot. Each slot contains a linked-list; when a collision occurs, the entry is added to the back of the list. The problem with this method is efficiency. In the worst case scenario, every key-value pair would be stored in one big linked-list in a single slot. That would make searching for a key O(n) instead of O(1).

- Trace through the following exercise with your student. The index of each element can be calculated using the following hash function: sum of the digits % 7 (where 7 is the size of the array).
  ![separate chaining](https://static.junilearning.com/java_level_3/multipleChaining.png)

**Open-addressing** only allows one key-value pair in each slot. When a collision occurs we **probe** through the table until an empty slot is found.

The three most popular ways to probe through a hash table are **linear probing**, **quadratic probing** and **double hashing**. In this course, we'll focus on linear probing because it's the simplest of the three.

For linear probing, every time there's a collision, the program will increment the index until it finds an open address.

- Trace through the following exercise with your student. The index of each element can be calculated using the following hash function: sum of the digits % 7 (where 7 is the size of the array). 
  ![open addressing](https://static.junilearning.com/java_level_3/openAddressing.png)

The problem with open-addressing is deletion. Say we insert two keys that generate the same hash code. If the first key is deleted, we can no longer find the second because we won't know that we need to probe to find it! A solution to this is the **lazy deletion** method, where items are flagged as deleted, rather than actually removed from the table. That way we can know if a particular slot used to be filled, potentially causing collisions, in which case we may need to probe to find what we're really looking for. Once a new item is hashed to a spot holding a "deleted" item, the deleted item is replaced with the new one.

### REHASHING

The **load factor** is the ratio of items to slots, and indicates how full a hash table is. A load factor of 0 means the hash table is empty, and a load factor of 1 means it's completely full. We use n/m to calculate the load factor, where n is the number of elements, and m is the size of the array.

Typically, the load factor should always stay below 0.5 (this means that less than half the table is filled at any given time).

When the load factor gets too high (> 0.5), or insertion fails, items will need to be **rehashed** into a bigger array. The array's new size should be the smallest prime number greater than two times the old size of the array.

The old hash codes can be stored, in order to avoid recalculation (as the keys are not changing), but they will need to be recompressed based on the size of the new, bigger array.

### AJ15 PROJECT 1: HASHMAP

PROJECT LINK:<https://repl.it/@JuniLearning/AJ15-HashMap-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ15-HashMap?skipMigration=1>

Make sure your student has a strong understanding of hash tables before beginning this project. Review all the method stubs and start planning how to implement them.

Brainstorm what helper methods might be useful to create. Then begin implementing the method stubs in the order they are declared.

The `getIndex()` method is especially crucial. Convert the key into a hash code, and then linear probe (if necessary) to find an open address. When probing through the table, stop at a tombstone if you are inserting, but keep probing if you're doing anything else.

Make sure that the student marks a Node as deleted with a tombstone rather than actually deleting the Node. Also make sure to update the variable `numNodes` during insertion and deletion.

There are many ways to rehash, but one the easiest is to save a copy of the existing table, replace the actual table with one that's larger, and then re-insert all the old Nodes from the copy. Make sure the student makes the new table size the smallest prime number greater than two times the existing table size.

Make sure to test your HashMap extensively. Add enough entries to require the table to rehash. Make sure that the `size()` method returns the correct number of Nodes after inserting, deleting, and rehashing. Test the rest of the public methods to make sure they work correctly.

**Instructor Note:** A great way to test the linear probing is to modify the hash function to return the same hash code for every object. That way you're guaranteed a collision every time!

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ15 PROJECT 2: JUNI SEARCH ENGINE

PROJECT LINK:<https://repl.it/@JuniLearning/AJ15-Search-Engine-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ15-Search-Engine?skipMigration=1>

Show the student the sample solution. Choose the `tech.txt` file and enter in a single technology related keyword at a time. Many common data structures, devices, and tech companies make great keywords. You can also browse the file for more ideas.

Start by pasting the HashMap that the student previously created into this project. Create an instance of the HashMap to store all the data.

Show the student how to use a Scanner to read from a file. Although this is new information, it should seem familiar since we've used Scanners so often. Make sure the student understands how to use a while loop to iterate through the file line by line. Also show the student how to use the `split()`method to parse a line into separate tokens.

Discuss how we might differentiate between lines that contain URLs, and lines that contain keywords. Also discuss how we might add the information to the HashMap.

Finally, prompt the user for a keyword and perform the search. Print the results, along with the total number of results. Help the student fine tune the UI and cover some basic error handling (such as if the user types in an invalid keyword).

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
