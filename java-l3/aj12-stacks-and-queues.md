### STACKS

The previous data structures could add and remove elements wherever we wanted. The next data structures have certain rules regarding where we can add and remove.

For example, a **stack** is a data structure where we can only add and remove the last element. We often think of stacks as growing vertically instead of horizontally like we do with arrays and lists. Because of this, we call the end of the stack the **top**.

A stack's two main functions are **push**, in which a new item is added to the top, and **pop**, in which we remove the item on top.

Because the last thing we push onto the stack will be the first thing we pop off, we call a stack a **Last In First Out (LIFO)** data structure.

- Draw a stack so the student can visualize what it looks like. Push to add an element to the top, and then pop to remove it.

The stack we will be implementing will employ the following operations:

- **Push** - add an item to the top of the stack.
- **Pop** - remove the most recently added item from the stack.
- **Top** - return the item on the top of the stack.
- **Empty** - return true if the stack is empty.

A stack can be implemented using either an array or a linked list. You can think of a stack as a new set of rules that are applied to a regular data structure (such as an array or linked list).

### AJ12 PROJECT 1: IMPLEMENTING A STACK

PROJECT LINK:<https://repl.it/@JuniLearning/AJ12-Stack-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ12-Stack?skipMigration=1>

Review the method stubs that are provided and start brainstorming how to implement them.

Explain the importance of keeping track of the top of the stack. What will we need to do to the `top` variable when we push or pop? Start implementing the methods with this in mind.

Explain the idea of **stack overflow** and have the student appropriately guard against pushing to a stack that's already full. Also help the student avoid popping from an empty stack. Throw the appropriate exceptions when they occur.

Test out the implementation by instantiating it in the main class. Try out the various public methods and make sure they work by printing out the stack after each operation.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### QUEUES

A **queue** is a data structure where we add to the back and remove from the front. "Queue" is a fancy word for a line that we wait in. Think of queues in computer science in the same way: new elements are added to the back of the line, and they wait until they get to the front to be removed.

A queue's two basic functions are **enqueue**, in which a new item is added to the back, and **dequeue**, in which the first item (the first in) is removed from the front.

Because the first thing that we enqueue will be the first thing we dequeue, we call a queue a **First In First Out (FIFO)** data structure.

The queue we will be implementing will employ the following operations:

- **Enqueue** - add an item to the end of the queue.
- **Dequeue** - remove the item from the front from the queue.
- **Front** - return the item at the front of the queue.
- **Empty** - return true if the queue is empty.

A queue, like a stack, can be implemented via an array or a linked list.

### AJ12 PROJECT 2: IMPLEMENTING A QUEUE

PROJECT LINK:<https://repl.it/@JuniLearning/AJ12-Queue-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ12-Queue?skipMigration=1>

Review the method stubs that are provided and start brainstorming how to implement them.

Before you begin, make sure your student understands how we can implement a queue using an array:

- Since the size of an array is static, use variables to keep track of the starting and ending positions of the queue.
- To enqueue, increment the ending position and add the new item.
- Dequeuing is a little less intuitive. Instead of deleting the first element, increment the starting position. This will cause the second element to become the first!
- When either our starting or ending positions reach the end of the array, we'll need them to wrap around to the beginning. We can do this by using the modulo operator (`%`)!

Test out the implementation by instantiating it in the main class. Try out the various public methods.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AJ12 SUPPLEMENTAL PROJECT 1: VALID PARENTHESES

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ12-Valid-Parentheses?skipMigration=1>

Using the stack you wrote earlier, write a method that takes in a string composed of parentheses `()`, braces  `{}`, and brackets `[]` , and returns whether the expression is valid or not. An expression is valid if each opening symbol has a corresponding closing symbol, and the symbols are properly nested; an example of a balanced expression is `([]{})`  as well as  `((([])))` , while  `([)]` is not balanced.

Hint: Push the opening symbols onto a stack, and only pop them off if there's a corresponding closing symbol. For example, a `(` on the top of the stack can only be popped off with a `)` not a `]` or `}`. If the expression is valid, the stack should be empty by the end!

CHALLENGING

### AJ12 SUPPLEMENTAL PROJECT 2: CALCULATOR WITH STACKS

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ12-Calculator-with-Stacks?skipMigration=1>

Create a calculator with a stack! Continuously prompt the user for input. Numbers are added to the top of the stack. Operators pop two numbers, perform the operation, and then push the result! If there are not enough numbers to perform an operation, do nothing. Listed below are the possible operators the user can utilize:

- "?" - display all numbers on the stack.
- "." - pop the last number added to the stack.
- "!" - end the program.
- "+" - add the last two numbers.
- "-" - subtract the last two numbers.
- "\*" - multiply the last two numbers.
- "/" - divide the last two numbers.
- "%" - mod the last two numbers.

**Instructor Note:** As there are several possible inputs the user can enter in, it may be useful to introduce the student to the concept of a switch-case. A do-while loop may be useful as well.

CHALLENGING

### AJ12 SUPPLEMENTAL PROJECT 3: IMPLEMENTING A DEQUE

PROJECT LINK:<https://repl.it/@JuniLearning/AJ12-Deque-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AJ12-Deque?skipMigration=1>

A deque (pronounced "deck"), sometimes called a double ended queue, is a queue that allows us to add and remove elements from both the front and the back. There are many ways to implement a deque, but one of the simplest involves a circular array. A circular array wraps around to the opposite end when we go out of bounds. It can be implemented by using the mod operator and by adding the length of the array to the index when it becomes negative. Use the starter code provided or adjust the code you wrote for a queue to implement a deque!
