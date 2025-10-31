### CHECK-IN #1: ACTORS

**Actors-1**: When working with Pygame, we first need to specify the dimension of our screen. How can we do this? Set the width of the screen to 500 and the height to 400.

**Actors-2, 3**: What is an Actor? Create a new actor `alien` with the "`alien`" image.

**Actors-4**: How would make sure that the alien starts off at the bottom right corner of the screen?

**Actors-5, 6**: Draw the alien on the screen.

**Actors-7**: What's a global variable? Create global variables `xspeed` and `yspeed`.

**Actors-8, 9**: Using the `yspeed` variable, make the alien move upwards on the screen. When the alien gets to the top of the screen, make the alien bounce off of the edge.

### CHECK-IN #1: EVENT LISTENERS

**Event Listeners-1**: What is an event listener? What are the two types of event listeners we've talked about so far?

**Event Listeners-2,3**: Make the alien change to the appropriate direction whenever one of the four arrow keys is pressed, and whenever the alien goes off the screen, make the alien bounce on the screen.

**Event Listeners-4,5,6**: When the left mouse button is clicked, make the alien go to where the user clicked on the screen.

### CHECK-IN #1: ZRECT AND DYNAMIC ATTRIBUTES

**ZRect-1**: What is a ZRect?

**ZRect-2, 3, 4**: Create a blue ZRect object at a random position on the screen of width 50 and height 50 and draw it on the screen.

**ZRect-5**: What are Dynamic Attributes? How can we use them in our game?

**ZRect-6**: Use dynamic variables to make the blue ZRect move up and down on the screen.

**ZRect-7**: When the alien collides with the blue ZRect, make the ZRect change to a random color.

**ZRect-8**: How would the behavior of your program change if you changed `.colliderect()` to `.contains()`?

### CHECK-IN #1: COLLECTIBLES

**Collectibles-1**: What happens when we want to have multiple boxes on the screen?

**Collectibles-2, 3**: Make 10 blue ZRects and put them into a list. Make them all move in a random direction on a screen and bounce off of the edges.

**Collectibles-4**: When any of them collide with the alien, make them change to a random color

**Collectibles-5**: When any of them collide with each other, make them bounce off of each other

### CHECK-IN #1: ADDITIONAL PRACTICE PROJECT

SOLUTION LINK :<https://static.junilearning.com/pygame/check_in_1_additional_practice_solution.py>

**Instructions**: Create a game where the alien needs to collect the coins on the screen. Whenever the alien collects one of the coins, the score goes up by 1. Watch out! If the alien touches one of the 3 red blocks moving up and down the screen, the player loses 10 points and the alien resets to a random position on the screen.
