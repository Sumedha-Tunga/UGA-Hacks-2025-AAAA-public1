import pygame
import sys
from pygame.locals import *
pygame.init
screen = pygame.display.set_mode((720, 720))
pygame.display.set_caption("WIZARD MOMENT")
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
