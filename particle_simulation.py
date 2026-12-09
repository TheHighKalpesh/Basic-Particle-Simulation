import pygame
import math
import random

pygame.init()

WIN = pygame.display.set_mode((900,500))
FPS = 60

#font = pygame.font.Font("ARIAL.TTF",20)

particles = []

class Particle:
    def __init__(self,x,y,dx,dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.G = 1
        self.mass = 1

    def force(self):
        fx = 0
        fy = 0
        for particle in particles:
            dx = particle.x - self.x
            dy = particle.y - self.y
            distance = math.hypot(dx, dy)
            if distance == 0:
                continue  # Avoid division by zero
            # Calculate gravitational force
            f = (self.G * self.mass * particle.mass) / (distance ** 2)
            fx += f * (dx / distance)  # Force in x-direction
            fy += f * (dy / distance)  # Force in y-direction

        self.dx += fx * 0.1
        self.dy += fy * 0.1
        self.x += self.dx
        self.y += self.dy    

        if self.x <= 0 or self.x >= 900:
            self.dx *= -1
        if self.y < 0 or self.y > 500:
            self.dy *= -1

def draw(clock):
    WIN.fill("black")
    #text_surface = font.render(f"FPS:{int(clock.get_fps())}", True, "white")
    #WIN.blit(text_surface,(820,10))
    for i in particles:
        pygame.draw.circle(WIN, "white", (i.x, i.y), 5)
    pygame.display.update()

def add_particle():
    for i in range(3):
        particles.append(Particle(
            random.randint(100, 800),  # Avoid spawning near edges
            random.randint(100, 400),  # Avoid spawning near edges
            random.uniform(-1, 1),     # Small initial velocity in x
            random.uniform(-1, 1),     # Small initial velocity in y
        ))

def main():
    clock = pygame.time.Clock()
    running = True
    add_particle()
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        draw(clock)
        for particle in particles:
            particle.force()
    pygame.quit()

main()
