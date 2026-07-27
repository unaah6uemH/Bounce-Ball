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

ui.fadeOut()

ui.nicknameScreen()

ui.fadeOut()

stageManager = StageManager()

selectedStage = ui.stageSelect()

stageManager.loadStage(selectedStage)

ui.fadeIn()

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
                ui.fadeOut()

                selectedStage = ui.stageSelect()

                stageManager.loadStage(selectedStage)

                spawnX, spawnY = stageManager.getSpawn()

                player.setSpawn(spawnX, spawnY)

                player.reset()

                ui.fadeIn()

    player.update(stageManager.getWalls())

    stageClear = stageManager.update(player)

    if stageClear:
        ui.fadeOut()

        ui.resultScreen(stageManager.currentStage, stageManager.getStageScore())

        ui.fadeIn()

        gameClear = stageManager.nextStage()

        if gameClear:
            ui.fadeOut()

            screen.fill(black)

            clearText = pygame.font.SysFont(None, titleFontSize).render("GAME CLEAR", True, green)

            screen.blit(clearText, (screenWidth // 2 - clearText.get_width() // 2, screenHeight // 2))

            pygame.display.flip()

            pygame.time.wait(3000)

            ui.fadeIn()

            running = False
        else:
            ui.fadeOut()

            spawnX, spawnY = stageManager.getSpawn()

            player.setSpawn(spawnX, spawnY)

            player.reset()

            ui.fadeIn()

            if stageManager.currentStage > ui.unlockedStage:
                ui.unlockedStage = stageManager.currentStage

    screen.fill(black)

    stageManager.draw(screen)

    player.draw(screen)

    ui.drawHud(stageManager.currentStage, stageManager.getTotalScore())

    pygame.display.flip()

    clock.tick(fps)

pygame.quit()