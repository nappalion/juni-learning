# BIGFOOT STARTER ------------------------------------------
'''
WIDTH,HEIGHT = 600,500
# create a bigfoot actor
bigfoot = Actor('bigfoot', center=(WIDTH/2,HEIGHT/2))
def update():
    # use the arrow keys to move bigfoot left and right
    if keyboard.left:
        bigfoot.x -= 8
    if keyboard.right:
        bigfoot.x += 8
# draw bigfoot
def draw():
    screen.clear()
    bigfoot.draw()
'''

# SHUFFLEBOARD STARTER -------------------------------
'''
WIDTH,HEIGHT = 600,400
# create actor for the shuffleboard puck
puck = Actor("puck", midleft = (15,HEIGHT/2))
puck.xspeed = 15
def update():
    # move the puck to the right
    puck.x += puck.xspeed
def draw():
    # draw the shuffleboard image
    screen.blit("shuffleboard",(0,0))
    # draw the puck
    puck.draw()
'''