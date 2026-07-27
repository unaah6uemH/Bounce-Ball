from settings import *
from obstacle import Wall, Spike, SlowBlock
from star import StarManager
from particle import ParticleManager
import math, pygame

class GoalFlag:
    def __init__(self):
        self.x = screenWidth - 80

        self.groundY = screenHeight

        self.poleHeight = 170

        self.flagWidth = 45

        self.flagHeight = 28

        self.time = 0

    def update(self):
        self.time += 0.08

    def draw(self, screen):
        poleTop = self.groundY - self.poleHeight

        poleBottom = self.groundY

        pygame.draw.line(screen, (220, 220, 220), (self.x, poleBottom), (self.x, poleTop), 4)

        points = []

        for i in range(6):
            px = self.x + i * (self.flagWidth / 5)

            py = (poleTop + math.sin(self.time + i * 0.7) * 4)

            points.append((px, py))

        points.append((self.x + self.flagWidth, poleTop + self.flagHeight))

        points.append((self.x, poleTop + self.flagHeight))

        pygame.draw.polygon(screen, (40, 220, 40), points)

class StageManager:
    def __init__(self):
        self.currentStage = 1

        self.walls = []
        self.spikes = []
        self.slowBlocks = []

        self.goalFlag = GoalFlag()
        self.starManager = StarManager()
        self.particleManager = ParticleManager()

        self.spawnX = ballRadius
        self.spawnY = groundY

        self.goalX = screenWidth - goalWidth

        self.loadStage(1)

    def loadStage(self, stageNumber):
        self.currentStage = stageNumber

        self.walls = []
        self.spikes = []
        self.slowBlocks = []

        if stageNumber == 1:
            self.spawnX = ballRadius
            self.spawnY = groundY

            self.walls = [
                Wall(350, groundLevel - 80, 30, 80),
                Wall(850, groundLevel - 100, 30, 100)
            ]

            self.spikes = [
                Spike(550, groundLevel - spikeHeight),
                Spike(1250, groundLevel - spikeHeight)
            ]

            self.slowBlocks = [
                SlowBlock(700, groundLevel - 30, 100, 30)
            ]

            self.starManager.load([
                (250, groundY - 120),
                (750, groundY - 130),
                (1400, groundY - 120)
            ])
        elif stageNumber == 2:
            self.spawnX = ballRadius
            self.spawnY = groundY

            self.walls = [
                Wall(300, groundLevel - 70, 30, 70),
                Wall(750, groundLevel - 120, 30, 120),
                Wall(1200, groundLevel - 90, 30, 90)
            ]

            self.spikes = [
                Spike(500, groundLevel - spikeHeight),
                Spike(1000, groundLevel - spikeHeight),
                Spike(1450, groundLevel - spikeHeight)
            ]

            self.slowBlocks = [
                SlowBlock(820, groundLevel - 30, 120, 30),
                SlowBlock(1350, groundLevel - 30, 100, 30)
            ]

            self.starManager.load([
                (200, groundY - 100),
                (850, groundY - 150),
                (1500, groundY - 130)
            ])
        elif stageNumber == 3:
            self.spawnX = ballRadius
            self.spawnY = groundY

            self.walls = [
                Wall(250, groundLevel - 90, 30, 90),
                Wall(700, groundLevel - 120, 30, 120),
                Wall(1150, groundLevel - 110, 30,110)
            ]

            self.spikes = [
                Spike(450, groundLevel - spikeHeight),
                Spike(900, groundLevel - spikeHeight),
                Spike(1400, groundLevel - spikeHeight)
            ]

            self.slowBlocks = [
                SlowBlock(560, groundY - 30, 100,30),
                SlowBlock(1300, groundY - 30, 100, 30)
            ]

            self.starManager.load([
                (150, groundY - 100),
                (800, groundY - 160),
                (1500, groundY - 180)
            ])

    def update(self, player):
        self.goalFlag.update()

        for spike in self.spikes:
            spike.update(player)

        for block in self.slowBlocks:
            block.update(player)

        collectedStars = self.starManager.update(player)

        for starX, starY in collectedStars:
            self.particleManager.createStarEffect(starX, starY)

        self.particleManager.update()

        if player.x >= self.goalFlag.x - 20:
            return True

        return False

    def draw(self, screen):
        for wall in self.walls:
            wall.draw(screen)

        for spike in self.spikes:
            spike.draw(screen)

        for block in self.slowBlocks:
            block.draw(screen)

        self.particleManager.draw(screen)

        self.starManager.draw(screen)

        self.goalFlag.draw(screen)

    def getWalls(self):
        return self.walls

    def getSpawn(self):
        return (self.spawnX, self.spawnY)

    def getStageScore(self):
        return self.starManager.getStageScore()

    def getTotalScore(self):
        return self.starManager.getTotalScore()

    def nextStage(self):
        if self.currentStage < totalStage:
            self.loadStage(self.currentStage + 1)

            return False

        return True