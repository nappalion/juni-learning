### Message Broadcasting

Previously, we learned about how to use conditional statements to do something *if* something else happens. However, we haven't learned how to make this work across different sprites. For example, we might want a sprite to say something once another sprite is done moving. In these situations, we use **message broadcasting**.

Open a new Scratch project. Have your student click on the Events section and and look at the `broadcast __` and `when I receive __` blocks. Explain that broadcasting is a way that sprites can send each other messages to trigger/start certain parts of our code.

Using [this project](https://scratch.mit.edu/projects/300994620/) as a rough guide, show the student how to make the ball start bouncing only after the cat is done talking.

### GS10 Project 1: Dance Off

Project link:<https://scratch.mit.edu/projects/301002220/>

Solution Link :<https://scratch.mit.edu/projects/300644693/>

It's dancing time! Let's give each sprite a turn to "perform" on the stage.

1\. When the green flag is clicked, make the ballerina glide to the middle of the stage and cycle twice through all of her costumes. When she's done, have her glide off to the right side of the stage.

2\. One by one, make each of the other dancers do the same thing. Can you add some clapping between each performer? We also need to be sure to make them start back on the left when the green flag is clicked!

3\. A dance party isn't very fun without music! Add some code to the backdrop so that it plays some dancing music forever. When Champ is done dancing, broadcast a message that stops the music.

4\. Can you make it so that the lights change, too? How about some clapping once everyone is done?

**Instructor Note**: For extra practice, the student can use their creativity to build their own custom Dance Off project. where each sprite will do something and then communicate to the next sprite to go. Apart from cycling through costumes, the student could also make sprites spin, draw a picture, move around on the screen, etc.

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS10 Project 2: Bowl Fill

Project link:<https://scratch.mit.edu/projects/303008513/>

Solution Link :<https://scratch.mit.edu/projects/302811491/>

Let's make a game where you control a bowl and try to collect various items!

1\. Start by programming the bowl so that it can be controlled by the arrow keys once the green flag is clicked.

2\. When a sprite is touched by the bowl, make it broadcast a message (like "Cheese touched", for example).

3\. Think about what each sprite should do when it receives these messages. Should they move? Make a sound? What should the bowl do?

4\. Add variables to your program that keep track of the number of times each object has been collected.

5\. Add a timer that stops the game after 15 seconds. When the timer runs out, broadcast a message that makes all sprites on the screen do something (e.g. spin in a circle, grow and shrink, etc.).

**Instructor Note**: As an extension, the student can turn Bowl Fill into a two player game (i.e. second bowl controlled with WASD)

When your student finishes their project, have them make a **Recording Studio Video** where they **_explain what the project does and how they programmed it_**. Finally, have them **share their project**!

### GS10 Supplemental Project 1: Magical Quest

Project link:<https://scratch.mit.edu/projects/330301165/>

Solution Link :<https://scratch.mit.edu/projects/328309254/>

**Instructor Note**: This project allows for a lot of creativity -- keep your student on track by deciding on a premise or short scene for the play, and cast relevant characters that already exist in Scratch or can be drawn quickly. Make sure they can map out the sequence of events (they can even write it in a comment block) before implementing their code!

Design your own play, and use the broadcast blocks to set up the scene changes and dialogue between characters!

1\. Come up with a story that involves 3-4 characters and scenes. You can use movies or your real life as inspiration!

2\. Add the sprites and backdrops you will need to your project.

3\. Make your story come to life! Broadcast messages between your sprites to make sure everything happens in the correct sequence.

Challenging

### GS10 Supplemental Project 2: Cartoon Crash

Project link:<https://scratch.mit.edu/projects/330302209/>

Solution Link :<https://scratch.mit.edu/projects/328312475/>

Pick a partner for Dani to play with, and they will bounce around the screen together!

1\. When the green flag is clicked, set up the Start button in the correct position, and have Dani explain the instructions.

2\. When the Start button is clicked, set up the sprites in the correct position.

3\. Program each sprite so that if it chosen (i.e. clicked on), it bounces around the room with Dani! If it is not chosen, it should also react appropriately.
