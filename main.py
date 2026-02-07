import pygame
import sys
#import assets

from pygame.locals import *
pygame.init()
font = pygame.font.Font(None, 40)
screen = pygame.display.set_mode((720, 720))
textBox = pygame.Rect(10, 10, 700, 140)
imageBox = pygame.Rect(10, 160, 700, 380)
decisionBox = pygame.Rect(10, 550, 700, 160)
gameText = "You are in a forest.\nThis is the game text."
choiceText = "> Reference\n> Of\n> Four\n> Lines"
gameTextSurface = font.render(gameText, True, (0, 0, 0))
choiceTextSurface = font.render(choiceText, True, (0, 0, 0))
pygame.display.set_caption("we can cross that bridge later")
FPS = pygame.time.Clock()
FPS.tick(30)
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  # Decision Tree Code Starts Here
  
  # Decision Tree Code Ends Here
  screen.fill((0,0,0))
  pygame.draw.rect(screen, (255, 0, 0), textBox)
  pygame.draw.rect(screen, (255, 0, 0), imageBox)
  pygame.draw.rect(screen, (255, 0, 0), decisionBox)
  pygame.draw.rect(screen, (255, 255, 255), textBox, 2)
  pygame.draw.rect(screen, (255, 255, 255), imageBox, 2)
  pygame.draw.rect(screen, (255, 255, 255), decisionBox, 2)
  screen.blit(gameTextSurface, textBox)
  screen.blit(choiceTextSurface, decisionBox)
  pygame.display.flip()
pygame.quit
sys.exit()
