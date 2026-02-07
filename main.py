import pygame
import sys
import assets

from pygame.locals import *
pygame.init
screen = pygame.display.set_mode((720, 720))
screen.fill(0,0,0)
pygame.display.set_caption("we can cross that bridge later")
FPS = pygame.time.Clock()
FPS.tick(30)
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  #Code Starts Here
  #Code Ends Here
  pygame.display.update()
pygame.quit
sys.exit()
