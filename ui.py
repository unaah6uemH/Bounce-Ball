import pygame
import sys
from settings import *

class UI:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock

        self.nickname = ""

        self.selectedStage = 1
        self.unlockedStage = 1

        self.titleFont = pygame.font.SysFont(None, titleFontSize)

        self.menuFont = pygame.font.SysFont(None, menuFontSize)

        self.normalFont = pygame.font.SysFont(None, normalFontSize)

        self.stageButton = pygame.Rect(screenWidth - 230, 20, 200, 50)

    def startScreen(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return

            self.screen.fill(black)

            titleText = self.titleFont.render(title, True, white)

            infoText = self.menuFont.render("PRESS ENTER", True, gray)

            self.screen.blit(titleText, (screenWidth // 2 - titleText.get_width() // 2, 200))

            self.screen.blit(infoText, (screenWidth // 2 - infoText.get_width() // 2, 350))

            pygame.display.flip()

            self.clock.tick(fps)

    def nicknameScreen(self):
        text = ""

        cursorVisible = True
        cursorTimer = 0

        inputBox = pygame.Rect(screenWidth // 2 - 250, 300, 500, 70)

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if text.strip():
                            self.nickname = text

                            return
                    elif event.key == pygame.K_BACKSPACE:
                        text = text[:-1]
                    else:
                        if len(text) < 12:
                            text += event.unicode

            cursorTimer += 1

            if cursorTimer >= fps // 2:
                cursorVisible = not cursorVisible

                cursorTimer = 0

            self.screen.fill(black)

            titleText = self.titleFont.render("ENTER NAME", True, white)

            nameText = self.menuFont.render(text, True, white)

            pygame.draw.rect(self.screen, gray, inputBox, 3)

            self.screen.blit(titleText, (screenWidth // 2 - titleText.get_width() // 2, 170))

            textX = inputBox.x + 15
            textY = inputBox.y + 15

            self.screen.blit(nameText, (textX, textY))

            if cursorVisible:
                cursorX = textX + nameText.get_width() + 5

                pygame.draw.rect(self.screen, white, (cursorX, textY, 3, 40))

            pygame.display.flip()

            self.clock.tick(fps)

    def stageSelect(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selectedStage -= 1

                        if self.selectedStage < 1:
                            self.selectedStage = 1
                    elif event.key == pygame.K_DOWN:
                        self.selectedStage += 1

                        if self.selectedStage > self.unlockedStage:
                            self.selectedStage = self.unlockedStage
                    elif event.key == pygame.K_RETURN:
                        return self.selectedStage

            self.screen.fill(black)

            titleText = self.titleFont.render("SELECT STAGE", True, white)

            self.screen.blit(titleText, (screenWidth // 2 - titleText.get_width() // 2, 100))

            for i in range(1, totalStage + 1):
                if i <= self.unlockedStage:
                    color = white
                else:
                    color = gray

                stageText = self.menuFont.render(f"Stage {i}", True, color)

                if i == self.selectedStage:
                    arrowText = self.menuFont.render("▶", True, white)

                    self.screen.blit(arrowText, (screenWidth // 2 - 180, 250 + (i - 1) * 80))

                self.screen.blit(stageText, (screenWidth // 2 - stageText.get_width() // 2, 250 + (i - 1) * 80))

            pygame.display.flip()

            self.clock.tick(fps)

    def drawHud(self, stage, score):
        stageText = self.normalFont.render(f"Stage : {stage}", True, white)

        scoreText = self.normalFont.render(f"Stars : {score}", True, yellow)

        nameText = self.normalFont.render(self.nickname, True, white)

        self.screen.blit(stageText, (20, 20))

        self.screen.blit(scoreText, (20, 60))

        self.screen.blit(nameText, (20, 100))

        pygame.draw.rect(self.screen, gray, self.stageButton)

        buttonText = self.normalFont.render("STAGE SELECT", True, black)

        self.screen.blit(buttonText, (self.stageButton.x + 10, self.stageButton.y + 10))

    def checkStageButton(self, position):
        if self.stageButton.collidepoint(position):
            return True

        return False

    def resultScreen(self, stage, score):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return

            self.screen.fill(black)

            texts = [
                f"STAGE {stage} RESULT",
                f"NAME : {self.nickname}",
                f"STARS : {score} / {starPerStage}",
                resultClear,
                "PRESS ENTER"
            ]

            for index, text in enumerate(texts):
                rendered = self.menuFont.render(text, True, white)

                self.screen.blit(rendered, (screenWidth // 2 - rendered.get_width() // 2, 150 + index * 70))

            pygame.display.flip()

            self.clock.tick(fps)