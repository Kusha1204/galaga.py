import pgzrun
import random

WIDTH = 1200
HEIGHT = 600

WHITE = (255,255,255)
BLUE = (0,0,255)

ship = Actor('galaga')
bug = Actor('bug')

ship.pos = (WIDTH//2, HEIGHT-60)

speed = 5

bullets = []

enemies = []

enemies.append(Actor(bug))
enemies[-1].x = 10
enemies[-1].y = -100

score = 0

def displayScore():
    screen.draw.text(str(score),  (50,30))

def on_key_down(key):
    if key == keys.SPACE
       bullets.append(Actor('bullet'))
       bullets[-1].x = ship,x
       bullets[-1].y = ship.y - 50

def update():
    global score
    if keyboard.left
       ship.x -= speed
       if ship.x <= 0:
           ship.x = 0

    elif keyboard.right:
        ship.x += speed
        if ship.x >= WIDTH:
            ship.x =WIDTH