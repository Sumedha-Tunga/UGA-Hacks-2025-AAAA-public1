import pygame
import sys
import assets

from pygame.locals import *
pygame.init
font = pygame.font.Font(None, 20)
screen = pygame.display.set_mode((720, 720))
screen.fill(0,0,0)
textBox = pygame.Rect(10, 10, 700, 200)
imageBox = pygame.Rect(10, 210, 700, 300)
decisionBox = pygame.Rect(10, 530, 700, 190)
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
  pygame.draw.rect(textBox)
  pygame.draw.rect(imageBox)
  pygame.draw.rect(decisionBox)
  pygame.display.update()
pygame.quit
sys.exit()
