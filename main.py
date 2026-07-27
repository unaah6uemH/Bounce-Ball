import pygame
import sys

from settings import *
from player import Player
from stage import StageManager
from ui import UI

pygame.init()

screen = pygame.display.set_mode((screenWidth, screenHeight))

pygame.display.set_caption(title)

clock = pygame.time.Clock()

ui = UI(screen, clock)

ui.startScreen()
ui.nicknameScreen()

stageManager = StageManager()
selectedStage = ui.stageSelect()
stageManager.loadStage(selectedStage)

player = Player()

spawnX, spawnY = stageManager.getSpawn()

player.setSpawn(spawnX, spawnY)

player.reset()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if ui.checkStageButton(event.pos):
                selectedStage = ui.stageSelect()

                stageManager.loadStage(selectedStage)

                spawnX, spawnY = stageManager.getSpawn()

                player.setSpawn(spawnX, spawnY)

                player.reset()

    player.update(stageManager.getWalls())

    stageClear = stageManager.update(player)

    if stageClear:
        ui.resultScreen(stageManager.currentStage, stageManager.getStageScore())

        gameClear = stageManager.nextStage()

        if gameClear:
            screen.fill(black)

            clearText = pygame.font.SysFont(None, titleFontSize).render("GAME CLEAR", True, green)

            screen.blit(clearText, (screenWidth // 2 - clearText.get_width() // 2, screenHeight // 2))

            pygame.display.flip()

            pygame.time.wait(3000)

            running = False
        else:
            spawnX, spawnY = stageManager.getSpawn()

            player.setSpawn(spawnX, spawnY)

            player.reset()

            if stageManager.currentStage > ui.unlockedStage:
                ui.unlockedStage = stageManager.currentStage

    screen.fill(black)

    stageManager.draw(screen)

    pygame.draw.rect(screen, goalColor, (screenWidth - goalWidth, 0, goalWidth, screenHeight))

    player.draw(screen)

    ui.drawHud(stageManager.currentStage, stageManager.getTotalScore())

    pygame.display.flip()

    clock.tick(fps)

pygame.quit()