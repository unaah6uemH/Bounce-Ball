import pygame
from settings import *

class Player:
    def __init__(self):
        self.radius = ballRadius

        self.width = self.radius * 2
        self.height = self.radius * 2

        self.spawnX = self.radius
        self.spawnY = groundY

        self.reset()

    def reset(self):
        self.x = self.spawnX
        self.y = self.spawnY

        self.velocityX = 0
        self.velocityY = 0

        self.speed = moveSpeed

        self.onGround = True

        self.slowTimer = 0

    def setSpawn(self, x, y):
        self.spawnX = x
        self.spawnY = y

    def autoJump(self):
        if self.onGround:
            self.velocityY = jumpPower

            self.onGround = False

    def applySlow(self):
        self.speed = slowSpeed
        self.slowTimer = fps * 2

    def update(self, walls):
        keys = pygame.key.get_pressed()

        self.velocityX = 0

        if keys[pygame.K_a]:
            self.velocityX = -self.speed
        elif keys[pygame.K_d]:
            self.velocityX = self.speed

        self.x += self.velocityX

        playerRect = self.getRect()

        for wall in walls:
            if playerRect.colliderect(wall.rect):
                if self.velocityX > 0:
                    self.x = wall.rect.left - self.radius
                elif self.velocityX < 0:
                    self.x = wall.rect.right + self.radius

        self.velocityY += gravity

        self.y += self.velocityY

        self.onGround = False

        playerRect = self.getRect()

        for wall in walls:
            if playerRect.colliderect(wall.rect):
                if self.velocityY > 0:
                    self.y = wall.rect.top - self.radius

                    self.velocityY = jumpPower

                    self.onGround = False
                elif self.velocityY < 0:
                    self.y = wall.rect.bottom + self.radius

                    self.velocityY = 0

        if self.y >= groundY:
            self.y = groundY

            self.velocityY = jumpPower

            self.onGround = False

        if self.x < self.radius:
            self.x = self.radius

        if self.x > screenWidth - self.radius:
            self.x = screenWidth - self.radius

        if self.slowTimer > 0:
            self.slowTimer -= 1

            if self.slowTimer == 0:
                self.speed = moveSpeed

    def die(self):
        self.reset()

    def getRect(self):
        return pygame.Rect(int(self.x - self.radius), int(self.y - self.radius), self.width, self.height)

    def draw(self, screen):
        pygame.draw.circle(screen, playerColor, (int(self.x), int(self.y)), self.radius)