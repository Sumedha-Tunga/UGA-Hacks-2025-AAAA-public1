import pygame
pygame.init
screen = pygame.display.set_mode((720, 720))
pygame.display.set_caption("WIZARD MOMENT")
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
pygame.quit
