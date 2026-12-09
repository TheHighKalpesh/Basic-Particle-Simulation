import pygame
import random
import math


pygame.init()

WIN = pygame.display.set_mode((1300, 700))
pygame.display.set_caption("SolarSystem")
FPS = 60

particles = []


class Particle:
    def __init__(self, x, y, dx, dy) -> None:
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.G = 0.5

    def force(self):

        fx = 0
        fy = 0
        for i in particles:

            if i != self:

                distance = math.sqrt((i.x - self.x) ** 2 + (i.y - self.y) ** 2)
                if distance > 0 and distance < 800:
                    force = self.G / (distance * distance)
                    fx += force * (i.x - self.x)
                    fy += force * (i.y - self.y)
        self.dx += fx * 0.5
        self.dy += fy * 0.5

        self.x += self.dx
        self.y += self.dy

        if self.x <= 0 or self.x >= 1300:
            self.dx *= -1
        if self.y < 0 or self.y > 700:
            self.dy *= -1


def add_particles():
    for i in range(500):
        particles.append(
            Particle(random.randint(0, 1300), random.randint(0, 700), 0, 0)
        )


def draw():
    WIN.fill("black")
    #for i in range(0,len(particles)):
    #    for j in range(i,len(particles)):
    #        pygame.draw.line(WIN,"blue",(particles[i].x,particles[i].y),(particles[j].x,particles[j].y))
    for i in particles:
        pygame.draw.circle(WIN, "white", (i.x, i.y), 5)
    pygame.display.update()


def main():
    clock = pygame.time.Clock()
    running = True
    add_particles()
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        draw()
        for particle in particles:
            particle.force()

    pygame.quit()


main()
