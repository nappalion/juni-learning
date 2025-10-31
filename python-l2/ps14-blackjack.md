### PS14 PROJECT 1: SIMPLE BLACKJACK

SOLUTION LINK :<https://repl.it/@JuniLearning/PS14-Simple-Blackjack?skipMigration=1>

You have all the knowledge and skills to build this game, and you should try to work on it as independently as you can. It incorporates almost all of the concepts we have learned throughout this course!

We're going to start with a simpler version of Blackjack, where we only use the cards with values 2 through 11. The player's hand is dealt first and the player can hit (i.e. get another card) as many times as desired, before the dealer goes. The dealer always has to hit until his hand is at least 17. Show the student the demo and have them play many hands so that they get to see all of the different rules.

Have the student write out the different steps for building the program, as comments in the code. We've provided some example steps below. Do *not*provide these steps directly to the student - the process of coming up with the steps themselves is just as critical as writing the actual program.

1\. Print out the instructions and tell the user to press Enter to play.

2\. Create a list to store the player's hand, and give the player two random cards between 2 and 11.

3\. Check if the player got blackjack. If so, they win immediately!

4\. Ask if the player wants to hit or stay.

5\. If the player wants to hit, add a new card to their hand. Check if they bust or if they got blackjack.

6\. Repeat steps 4 and 5 until the player wants to stay.

7\. Now create a list to store the dealer's hand, and give the dealer two random cards between 2 and 11.

8\. Check if the dealer got blackjack. If so, they win immediately!

9\. Continue adding cards to the dealer's hand until his hand is at least 17. After adding each card, check if they bust or if they got blackjack.

10\. If the game is still going, see whose hand wins or if it's a tie.

11\. Tell the user to press Enter to play again (repeat steps 2-10).

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS14 PROJECT 2: ADVANCED BLACKJACK

SOLUTION LINK :<https://repl.it/@JuniLearning/PS14-Advanced-Blackjack?skipMigration=1>

**Instructor Note**: This version is for advanced students only. It is significantly more involved, and finishing Simple Blackjack is sufficient for completing this module.

Show the student the demo. How is this version different than Simple Blackjack? The main differences are that this version deals and prints out all of the cards in a deck (including Ace, Jack, Queen, and King), and it treats an Ace as worth either 1 or 11.

The student can choose to either create a copy of their Simple Blackjack code to work off of or to start from Scratch. In the comments, plan out the new ideas that need to be added to the code:

1\. We need a dictionary to map the values of 1, 11, 12, and 13 to their proper names (Ace, Jack, Queen, King).

2\. We need a `printHand()` function that takes in a list of cards and prints out the cards with the proper names.

3\. We need a `calcHandValues()` function that takes in a list of cards and returns a list of all the possible values this hand can be worth (because Ace is worth 1 or 11).

4\. We need a `getFinalValue()` function that takes in a list of cards and returns the best resulting value from that hand (because Ace is worth 1 or 11).

Note that the rest of the logic for the game is almost identical to Simple Blackjack. Whenever we want to get the value of a hand, we just have to use `calcHandValues()` instead of simply summing the list. If we are checking whether a player has busted, then we can use the minimum value from this list. Also, when we compare the value of the player's hand to the dealer's hand, we have to use `getFinalValue()`.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### PS14 SUPPLEMENTAL PROJECT 1: GAME OF WAR

SOLUTION LINK :<https://repl.it/@JuniLearning/PS14-Game-of-War?skipMigration=1>

Simulate a simple game of War! In this two-player card game, each player has a hand of shuffled cards. Each player plays the top card off of their hand, and the player with the higher card wins. For our simulation, have each player draw a card by picking a random number between 2 to 10; the player with the higher number wins that round. If it is a tie, then neither player wins. Play 10 rounds, printing out the results of each round, and then print out final scores (i.e. the total number of rounds won by each player). Use the `time` module to generate realistic pauses throughout the simulation!

MEDIUM

### PS14 SUPPLEMENTAL PROJECT 2: MASTERMIND

SOLUTION LINK :<https://repl.it/@JuniLearning/PS14-Mastermind?skipMigration=1>

In Mastermind, the user has to crack the secret code. The code is composed of 4 digits between 0 and 4. Every time the player guesses, the computer reveals how many digits were correct, and how many were close. A correct digit has the correct value, and is in the correct place. A close digit has the correct value but is in the wrong place.
