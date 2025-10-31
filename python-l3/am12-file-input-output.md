### WRITING TO A FILE

Reference: <https://repl.it/@JuniLearning/AM12-File-Writing?skipMigration=1>

**Instructor Note**: When using the Juni IDE, using `open("filename.txt", "w+")` will automatically create a file. If you end up needing to remove a file, you can do so using:\
`import os`\
`os.remove("filename.txt")`

So far we have simply made our programs display their output in the console. This is fine for smaller outputs, but many times computer scientists need to store that output so that it can be used later.

We could copy the output from the console and put it into a file, but that makes it possible to introduce human error and inefficiencies into the situation. Besides, for really large outputs, the console can't even display everything that we would like to copy! There must be a way to automate the process.

Explain to the student that we can make our code open and/or create a file, and then write information to that file rather than just printing it to the console.

Show the student how to open a file in Python with `f = open("numbers.txt","w+")` and write to it with `f.write("Hello World!")`.

Have the student update the code to print "This is line x", where x goes from 1 to 10.

### AM12 PROJECT 1: CRAZY NAME TAGS PRINTER

SOLUTION LINK :<https://repl.it/@JuniLearning/AM12-Crazy-Name-Tags-Printer?skipMigration=1>

Have the student ask the user for their name, and then write the name letter by letter into an external file.

Then have the student write the name by every other letter to the same file. Then have them write the name backwards letter by letter to the same file!

**Bonus**: What if we wanted each spelling to be in its own file? Have the student modify the code accordingly.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### READING FROM A FILE

Reference: <https://repl.it/@JuniLearning/AM12-Reading-from-a-File>

**Instructor Note**: This can be added on to the file created earlier when file writing was first introduced.

Now that we have a way of storing information into files, we would like a way to get it out as well. Again, we could just copy and paste it into the console or straight into our program, but we are seeking a way to make things more automatic.

Before we read a file, we should be aware of how it is structured. For example, one file may have a bunch of numbers on a single line separated by commas, and another could have a list of numbers with a single number per line.

Show the student how to read from numbers.txt using both `f.read()` and `f.readlines()`. Discuss the difference between the two functions.

- If we use `f.read()` and store the output in a variable called `text`, `text` is a string that consists of the entire contents of the file `f`.
- If we want to separate each of the words in text, we can use `.split()` command, which splits up a string based on the spaces such that `"I like dogs".split()` results in the following list: `["I", "like", "dogs"]`.
- If we know we want to store all of the words from our file in a list, however, it is easiest to use `f.readlines()`, which combines the last two steps into one!

Any time you read a line from a file, there is an invisible end-of-line character `'\n'` tacked on to the end of each line, which signifies the start of a new line. We do not see this character when we type, but it is still there!

- Have the student print 'Hello World' and 'Hello World\n' to see the difference.
- To get rid of this character, we need to use the `.strip()` command, which strips a line of its end-of-line character.
- If we want to get rid of all of the end of line characters from your file input all at once, we can use the following line of code: `lines = [line.strip() for line in lines]`.

Have the student read a file of several lines using the `.readlines()`command. They should store the output of the command in a variable, print the variable, strip each line of its end-of-line character, and print the variable again to see the difference.

### AM12 PROJECT 2: FILE IO AND DICTIONARIES

PROJECT LINK:<https://repl.it/@JuniLearning/AM12-File-IO-and-Dictionaries-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AM12-File-IO-and-Dictionaries?skipMigration=1>

Read each line from the given input file into a dictionary. Every other line, starting from the first line, is a key, with the subsequent line being its value (in other words, odd number lines contain a key, and the even number lines contain the corresponding value).

Note: If your student needs to review dictionaries and their syntax, run through the following dictionary practice with them: <https://repl.it/@JuniLearning/PS7-Dictionaries-Practice>.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### AM12 PROJECT 3: JUNI LATIN WITH FILE IO

PROJECT LINK:<https://repl.it/@JuniLearning/AM12-Juni-Latin-with-File-IO-Starter?skipMigration=1>

SOLUTION LINK :<https://repl.it/@JuniLearning/AM12-Juni-Latin-with-File-IO?skipMigration=1>

Read the sentences from the "input" text file into the program, and run each word through your Juni Latin `translate` function to get a resulting sentence that is completely in Juni Latin. Think about what kind of input the function takes, and how you can prepare a string before passing it into the function. Write out the resulting translation to a file.

**Bonus**: Some of the sentences in the second file contain punctuation. Can you figure out a way to translate the sentences correctly and still keep the punctuation in the logically correct place?

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!
