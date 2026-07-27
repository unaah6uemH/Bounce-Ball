import pygame, random

class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y

        self.dx = random.uniform(-3, 3)
        self.dy = random.uniform(-4, 0)

        self.radius = random.uniform(2, 4)

        self.life = 30

        self.color = color

    def update(self):
        self.x += self.dx
        self.y += self.dy

        self.dy += 0.15

        self.life -= 1

        return self.life > 0

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)


class ParticleManager:
    def __init__(self):
        self.particles = []

    def createStarEffect(self, x, y):
        for i in range(10):
            self.particles.append(Particle(x, y, (255, 255, 0)))

    def update(self):
        self.particles = [
            particle

            for particle in self.particles

            if particle.update()
        ]

    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)