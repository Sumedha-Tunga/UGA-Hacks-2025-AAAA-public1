import pygame
import sys
from pygame.locals import *
pygame.init
screen = pygame.display.set_mode((720, 720))
pygame.display.set_caption("WIZARD MOMENT")
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  #Code
  pygame.display.update()
pygame.quit
sys.exit()
