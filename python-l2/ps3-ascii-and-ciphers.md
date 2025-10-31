### ASCII AND CIPHERS

**ASCII** is a language in which every possible letter (or character) is represented by a number. This standard ensures that computers can communicate to each other about characters properly. You can show the student an ASCII table online. For example, the letter `a` is 97 in ASCII, the letter `A` is 65, and the character `space` is 32.

In Python, to convert a character to ASCII, we use the `ord()` function. To convert a character from its ASCII number, we use the `chr()` function. Try a few examples.

A **cipher** is a secret code that helps put a message into secret writing. Only the people who know how the message was encoded can decode it. For example, ciphers may have been used between spies to communicate to one another. We are going to program some ciphers today!

### PS3 PROJECT 1: SIMPLE CIPHER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS3-Simple-Cipher?skipMigration=1>

Ask the user for a secret message. Then, print out the message translated into ASCII, with a space between each character. The student can just start by printing the ASCII number in the loop first. You may have to show them how to use `+=` for string concatenation.

Now, we will make the cipher more difficult. This time, ask for another secret message, but print out the message translated into ASCII, with a constant number (a key) added to each number. This is the secret key the recipient would use to decode your message.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS3 PROJECT 2: CAESAR CIPHER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS3-Caesar-Cipher?skipMigration=1>

This time, our secret message will be encoded with letters. Show the student the demo solution. Ask the user for a secret message and a key. The program should print out the message with each letter shifted forward in the alphabet by the key amount. Remind the student how to use `chr()` to convert an ASCII number into a character.

What happens if the letter goes past the end of the alphabet? How can we make sure to start over at the beginning of the alphabet?

Now, ask the user for a message to decrypt and the correct decryption key. The program should print out the correct message with each letter shifted backward in the alphabet by the key amount. This time, what happens if the letter goes past the beginning of the alphabet How can we make sure to wrap to the end of the alphabet?

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS3 SUPPLEMENTAL PROJECT 1: ASCII ART

SOLUTION LINK :<https://repl.it/@JuniLearning/PS3-ASCII-Art?skipMigration=1>

Write a program that asks for a number and then prints out a grid of # symbols with these dimensions.

MEDIUM

### PS3 SUPPLEMENTAL PROJECT 2: UPPERCASE TO LOWERCASE

SOLUTION LINK :<https://repl.it/@JuniLearning/PS3-Uppercase-to-Lowercase?skipMigration=1>

Ask the user for a word in all uppercase. Convert this word using all lowercase, using the `ord()` and `chr()` functions. Do not use the `lower()`function!

Hint: You will need to calculate the numerical ASCII difference between a capital letter and its lowercase version.

CHALLENGING

### PS3 SUPPLEMENTAL PROJECT 3: NESTED BOXES

SOLUTION LINK :<https://repl.it/@JuniLearning/PS3-Nested-Boxes?skipMigration=1>

Write a program that prints out the following pattern, using as few lines of code as you can:

###

#

###

####

#

#

####

#####

#

#

#

#####

######

#

#

#

#

######

MEDIUM

### PS3 SUPPLEMENTAL PROJECT 4: PASSWORD CRACKER

SOLUTION LINK :<https://repl.it/@JuniLearning/PS3-Password-Cracker?skipMigration=1>

You're given an encrypted string for a secret password: `tavaenryvahwribyv`. You know that in order to get to this encrypted version of the password, the original password was run through a Caesar cipher and then reversed. Without knowing the key for the Caesar cipher, write a program to undo this encryption by printing out all 26 possibilities of the original password, and then take a guess at which of the possibilities is most likely to have been somebody's password.
