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
pygame.display.set_caption("THE LOST CITY OF ATLANTA")
index = 0
# String vars for game state
currentLocation = "home"
gameText = "You are in a forest.\nThis is the game text."
choiceText = "> Reference\n> Of\n> Four\n> Lines"
# Limit FPS for better performance
FPS = pygame.time.Clock()
FPS.tick(30)
# Game loop
running = True
while running:
  # Check for quit
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  # Choice index / input handling.
  # Decision Tree Code Starts Here
  if (currentLocation == "home"):
    gameText = "Welcome to The Lost City of Atlanta"
    choiceText = "Start\nQuit"
  # Decision Tree Code Ends Here
  screen.fill((0,0,0))
  # Draw all relevant rectangles.
  pygame.draw.rect(screen, (220, 220, 220), textBox)
  pygame.draw.rect(screen, (220, 220, 220), imageBox)
  pygame.draw.rect(screen, (220, 220, 220), decisionBox)
  pygame.draw.rect(screen, (255, 255, 255), textBox, 2)
  pygame.draw.rect(screen, (255, 255, 255), imageBox, 2)
  pygame.draw.rect(screen, (255, 255, 255), decisionBox, 2)
  # Handle text newlines. Render text.
  lines = gameText.split('\n')
  for i, line in enumerate(lines):
    gameTextSurface = font.render(line, True, (0, 0, 0))
    screen.blit(gameTextSurface, (textBox.x + 10, textBox.y + 10 + i * font.get_height()))
  lines = choiceText.split('\n')
  for i, line in enumerate(lines):
    color = (100, 100, 100)
    if i == index:
      color = (0, 0, 0)
    choiceTextSurface = font.render("> " + line, True, color)
    screen.blit(choiceTextSurface, (decisionBox.x + 10, decisionBox.y + 10 + i * font.get_height()))
  # Update display
  pygame.display.flip()
pygame.quit
sys.exit()
