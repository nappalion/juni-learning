# images courtesy of Scratch

import time
import pygame
import random

WIDTH = 500
HEIGHT = 400

# rocket
rocket = Actor('rocket', (200, 360))

# rocks
rock1 = Actor('rocks', (300, 0))
rock2 = Actor('rocks2', (100, -2))
rock3 = Actor('rocks3', (200, -10))
rocks = [rock1, rock2, rock3]

# lives
lives = 3


def draw():

    screen.clear()

    if lives > 0:
        rocket.draw()
        rock1.draw()
        rock2.draw()
        rock3.draw()
        screen.draw.text("Lives: ", center=(35, 25), fontsize=30, color=(255, 255, 255))
        screen.draw.text(str(lives), center=(40, 55), fontsize=30, color=(255, 255, 255))
    else:
        screen.draw.text("GAME OVER", center=(250,200), fontsize=100, color=(255, 255, 255))

def checkCollision():
    for r in rocks:
        if rocket.colliderect(r):
            resetRock(r)
            return True
    return False

def moveRocket():

    rocket.image = 'rocket'

    if (keyboard.left):
        rocket.image = 'rocket-left'
        if (rocket.x > 40):
            rocket.x -= 7

    if (keyboard.right):
        rocket.image = 'rocket-right'
        if (rocket.x < 460):
            rocket.x += 7

def moveRocks():
    rock1.y += 5
    rock2.y += 6
    rock3.y += 7
    rock1.angle += 1
    rock2.angle += 1
    rock3.angle += 1
    if rock1.y > HEIGHT:
        resetRock(rock1)

    if rock2.y > HEIGHT:
        resetRock(rock2)

    if rock3.y > HEIGHT:
        resetRock(rock3)

def resetRock(rock):
    rock.x = random.randint(50, WIDTH - 50)
    rock.y = 0


def update():
    global lives

    if checkCollision():
        lives -= 1

    moveRocket()
    moveRocks()