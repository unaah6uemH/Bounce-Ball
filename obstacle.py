import pygame
from settings import *

class Wall:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def draw(self, screen):
        pygame.draw.rect(screen, wallColor, self.rect)

class Spike:
    def __init__(self, x, y, width=spikeWidth, height=spikeHeight):
        self.x = x
        self.y = y

        self.width = width
        self.height = height

        self.points = [
            (self.x, self.y + self.height),
            (self.x + self.width / 2, self.y),
            (self.x + self.width, self.y + self.height)
        ]

    def update(self, player):
        playerX = player.x
        playerY = player.y

        if playerX < self.x:
            return

        if playerX > self.x + self.width:
            return

        topY = self.y + self.height - (abs(playerX - (self.x + self.width / 2)) / (self.width / 2) * self.height)

        if playerY + player.radius >= topY:
            player.die()

    def draw(self, screen):
        pygame.draw.polygon(screen, spikeColor, self.points)

class SlowBlock:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

        self.isTouching = False

    def update(self, player):
        if self.rect.colliderect(player.getRect()):
            if not self.isTouching:
                player.applySlow()

                self.isTouching = True
        else:
            self.isTouching = False

    def draw(self, screen):
        pygame.draw.rect(screen, slowBlockColor, self.rect)