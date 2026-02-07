import pygame
import sys
# TODO: import assets
from pygame.locals import *
pygame.init()
# Set up pygame variables and display elements
font = pygame.font.Font(None, 40)
screen = pygame.display.set_mode((720, 720))
textBox = pygame.Rect(10, 10, 700, 140)
imageBox = pygame.Rect(10, 160, 700, 380)
decisionBox = pygame.Rect(10, 550, 700, 160)
pygame.display.set_caption("we can cross that bridge later")
# Declare text strings.
gameText = "You are in a forest.\nThis is the game text."
choiceText = "> Reference\n> Of\n> Four\n> Lines"
# Limit FPS for better performance
FPS = pygame.time.Clock()
FPS.tick(30)
# Game loop and check for quit
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  # Decision Tree Code Starts Here
  
  # Decision Tree Code Ends Here
  screen.fill((0,0,0))
  # Draw all relevant rectangles.
  pygame.draw.rect(screen, (255, 0, 0), textBox)
  pygame.draw.rect(screen, (255, 0, 0), imageBox)
  pygame.draw.rect(screen, (255, 0, 0), decisionBox)
  pygame.draw.rect(screen, (255, 255, 255), textBox, 2)
  pygame.draw.rect(screen, (255, 255, 255), imageBox, 2)
  pygame.draw.rect(screen, (255, 255, 255), decisionBox, 2)
  # Handle text newlines. Render text.
  lines = gameText.splitlines()
  for i, line in enumerate(lines):
    gameTextSurface = font.render(gameText, True, (0, 0, 0))
    screen.blit(gameTextSurface, (textBox.x, textBox.y + i * font.get_height()))
  lines = choiceText.splitlines()
  for i, line in enumerate(lines):
    choiceTextSurface = font.render(choiceText, True, (0, 0, 0))
    screen.blit(choiceTextSurface, (decisionBox.x, decisionBox.y + i * font.get_height()))
  # Update display
  pygame.display.flip()
pygame.quit
sys.exit()
