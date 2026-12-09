import pygame
import random

WIDTH = 900
HEIGHT = 600
FPS = 60

win = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Rain Animation")

drops = []

class RainDrop:
    def __init__(self):
        self.x = random.randrange(0,WIDTH)
        self.y = 0
        self.width = 5
        self.height = 7
        self.color = "blue"
        self.velY = 0
    
    def update(self):
        self.y += 10
        #self.y += self.velY
            

def create_drops():
    if len(drops) <= 200:
        for i in range(5):
            drop = RainDrop()
            drops.append(drop)

def draw():
    win.fill("black")
    for drop in drops:
        rect = pygame.Rect(drop.x,drop.y,drop.width,drop.height)
        pygame.draw.rect(win,"blue",rect)
        drop.update()
        if drop.y >= HEIGHT:
            drops.remove(drop)
    pygame.display.update()

def main():
    running = True
    clock = pygame.time.Clock()
    create_drops()
    while running:
        clock.tick(FPS)
        create_drops()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        draw()
        #print(len(drops))
    pygame.quit()

main()
