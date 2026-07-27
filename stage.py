from settings import *
from obstacle import Wall, Spike, SlowBlock
from star import StarManager

class StageManager:
    def __init__(self):
        self.currentStage = 1

        self.walls = []
        self.spikes = []
        self.slowBlocks = []

        self.starManager = StarManager()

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
                Wall(350, groundY - 80, 30, 80),
                Wall(850, groundY - 100, 30, 100)
            ]

            self.spikes = [
                Spike(550, groundY - spikeHeight),
                Spike(1250, groundY - spikeHeight)
            ]

            self.slowBlocks = [
                SlowBlock(700, groundY - 30, 100, 30)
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
                Wall(300, groundY - 70, 30, 70),
                Wall(750, groundY - 120, 30, 120),
                Wall(1200, groundY - 90, 30, 90)
            ]

            self.spikes = [
                Spike(500, groundY - spikeHeight),
                Spike(1000, groundY - spikeHeight),
                Spike(1450, groundY - spikeHeight)
            ]

            self.slowBlocks = [
                SlowBlock(820, groundY - 30, 120, 30),
                SlowBlock(1350, groundY - 30, 100, 30)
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
                Wall(250, groundY - 90, 30, 90),
                Wall(700, groundY - 120, 30, 120),
                Wall(1150, groundY - 110, 30,110)
            ]

            self.spikes = [
                Spike(450, groundY - spikeHeight),
                Spike(900, groundY - spikeHeight),
                Spike(1400, groundY - spikeHeight)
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
        for spike in self.spikes:
            spike.update(player)

        for block in self.slowBlocks:
            block.update(player)

        self.starManager.update(player)

        if player.x >= self.goalX:
            return True

        return False

    def draw(self, screen):
        for wall in self.walls:
            wall.draw(screen)

        for spike in self.spikes:
            spike.draw(screen)

        for block in self.slowBlocks:
            block.draw(screen)

        self.starManager.draw(screen)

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