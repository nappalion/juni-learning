import random

WIDTH = 800
HEIGHT = 600

spaceship = Actor("spaceship", (WIDTH/2 - 50, 550))
target1 = Actor("target", (random.randint(100, WIDTH-100), random.randint(100, HEIGHT - 200)))
target2 = Actor("target", (random.randint(100, WIDTH-100), random.randint(100, HEIGHT - 200)))


def draw():
    screen.clear()


    spaceship.draw()
    target1.draw()
    target2.draw()


def moveShip():
    if (keyboard.left) and spaceship.x > 30:
        spaceship.x -= 15

    if (keyboard.right) and spaceship.x < 770:
        spaceship.x += 15


def update():
        moveShip()