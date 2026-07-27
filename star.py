import pygame, math, random
from settings import *

class Star:
    def __init__(self, x, y):
        self.x = x
        self.baseY = y
        self.y = y

        self.radius = starRadius

        self.collected = False

        self.animationTime = random.uniform(0, 6.28)

        self.effectTimer = 0

    def update(self, player):
        self. animationTime += 0.05

        self.y = self.baseY + math.sin(self.animationTime) * 6


        if self.collected:
            if self.effectTimer > 0:
                self.effectTimer -= 1

            return False

        dx = self.x - player.x
        dy = self.y - player.y

        distance = (dx ** 2 + dy ** 2) ** 0.5

        if distance <= self.radius + player.radius:
            self.collected = True

            self.effectTimer = 15

            return True

        return False

    def draw(self, screen):
        if self.collected:
            if self.effectTimer > 0:
                size = self.radius + (15 - self.effectTimer)

                pygame.draw.circle(screen, white, (int(self.x), int(self.y)), size, 2)

            return

        brightness = 200 + int(55 * math.sin(self.animationTime * 2))

        color = (255, brightness, 0)

        outer = self.radius
        inner = self.radius * 0.45

        points = []

        for i in range(10):
            angle = math.pi / 2 + i * math.pi / 5

            if i % 2 == 0:
                r = outer

            else:
                r = inner

            x = self.x + math.cos(angle) * r
            y = self.y - math.sin(angle) * r

            points.append((x, y))

        pygame.draw.polygon(screen, starColor, points)

class StarManager:
    def __init__(self):
        self.stars = []

        self.totalScore = 0
        self.stageScore = 0

    def load(self, positions):
        self.stars = []

        self.stageScore = 0

        for position in positions:
            self.stars.append(Star(position[0], position[1]))

    def update(self, player):
        collectedStars = []

        for star in self.stars:

            if star.update(player):
                self.stageScore += 1
                self.totalScore += 1

                collectedStars.append((star.x, star.y))

        return collectedStars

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