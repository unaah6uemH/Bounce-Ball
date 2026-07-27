import pygame
from settings import *

class Star:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.radius = starRadius

        self.collected = False

    def update(self, player):
        if self.collected:
            return False

        dx = self.x - player.x
        dy = self.y - player.y

        distance = (dx ** 2 + dy ** 2) ** 0.5

        if distance <= self.radius + player.radius:
            self.collected = True

            return True

        return False

    def draw(self, screen):
        if self.collected:
            return

        pygame.draw.circle(screen, starColor, (int(self.x), int(self.y)), self.radius)

class StarManager:
    def __init__(self):
        self.stars = []

        self.totalScore = 0

    def load(self, positions):
        self.stars = []

        for position in positions:
            self.stars.append(Star(position[0], position[1]))

    def update(self, player):
        for star in self.stars:
            if star.update(player):
                self.totalScore += 1

    def draw(self, screen):
        for star in self.stars:
            star.draw(screen)

    def getStageScore(self):
        score = 0

        for star in self.stars:
            if star.collected:
                score += 1

        return score

    def getTotalScore(self):
        return self.totalScore

    def resetStage(self):
        for star in self.stars:
            star.collected = False

    def resetAll(self):
        self.stars = []

        self.totalScore = 0