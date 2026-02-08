import pygame
import sys
import random
import imageDict
import wizard
from pygame.locals import *
pygame.init()
# Set up and start music and button press sound
pygame.mixer.music.load("atlanta.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)
sound_effect = pygame.mixer.Sound("button.mp3")
# Set up pygame variables and display elements
font = pygame.font.Font(None, 40)
screen = pygame.display.set_mode((720, 720))
textBox = pygame.Rect(10, 10, 700, 140)
imageBox = pygame.Rect(10, 160, 700, 380)
decisionBox = pygame.Rect(10, 550, 700, 160)
wizardBox = pygame.Rect(10, 440, 100, 100)
statBox = pygame.Rect(480, 160, 230, 50)
pygame.display.set_caption("THE LOST CITY OF ATLANTA")
def manaPopup():
  popupBox = pygame.Rect(30, 180, 660, 340)
  manaSurface = font.render("Not enough Mana!", True, color)
  screen.blit(manaSurface, (popupBox.x + 10, popupBox.y + 10))
  pygame.display.flip()
  pygame.time.wait(5)
index = 0
# String vars for game state
currentLocation = "home"
gameText = "Welcome to The Lost City of Atlanta"
choiceText = ("Start", "Quit")
selected = False
index = 0
# Limit FPS and input for better performance
FPS = pygame.time.Clock()
pygame.key.set_repeat(200, 150)
# Game loop
running = True
while running:
  selected = False
  # Input handling.
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_UP:
        sound_effect.play()
        if index > 0:
          index -= 1
      if event.key == pygame.K_DOWN:
        sound_effect.play()
        if index < len(choiceText) - 1:
          index += 1
      if event.key == pygame.K_RETURN:
        sound_effect.play()
        selected = True
  # Decision Tree Code Starts Here
  if selected == True:
    if (currentLocation == "home" and index == 0):
      currentLocation = "Sanford Stadium"
      index = 0
      gameText = ("Hello Young Wizard, you have mysteriously appeared in the modern world\n"
      "and are on a journey to reach The Convention in the Lost City of Atlanta\n"
      "Ahead of you are 2 choices, which would you like to choose")
      choiceText = ("Use 5 mana and reduce HP to 1 to teleport to\nAthen's Ben Epps Airport to fly a plane to Atlanta's\nHartsfield-Jackson International Airport",
      "Walk all the way to the AMC Theatre in Bethlehem")
    elif (currentLocation == "home" and index == 1):
      running = False
    elif (currentLocation == "Sanford Stadium" and index == 0):
      currentLocation = "airport"
      index = 0
      wizard.mana = 0
      wizard.hp = 1
      gameText = "You have flown to Atlanta's Hartfield-Jackson International Airport"
      choiceText = ("Take a car to The Convention", "Walk all the way to the GWCC")
    elif (currentLocation == "airport" and index == 0):
      currentLocation = "The Convention"
      index = 0
      traffic = random.randint(0, 100)
      if (traffic <= 5):
        gameText = "You drive to the convention using inner roads and make it to THE Convention in 20 minutes and have a great time. YOU WIN!"
        choiceText = ("Exit",)
      elif (traffic > 5):
        gameText = "You take an exit because the inner roads to the convention center are blocked off, but the route you take gets you SO STUCK in I-75/I-85 merger traffic that you miss THE Convention altogether. YOU LOSE."
        choiceText = ("Exit",)
    elif (currentLocation == "airport" and index == 1):
      currentLocation = "The Convention"
      index = 0
      gameText = "You walk to the convention and have an amazing time before heading back to your world. YOU WIN!"
      choiceText = ("Exit",)
    elif (currentLocation == "Sanford Stadium" and index == 1):
      currentLocation = "amc"
      index = 0
      gameText = "You watch a Harry Potter movie and are deeply dissapointed at humans' knowledge of wizard history"
      choiceText = ("Use 3 Mana to teleport to the Gwinett Palace Mall", "Use 1 Mana to spawn in 3 friends and a car outer shell with a valid GA license plate on it", 
                    "Hitchhike down US-29 until Tom-Moreland Interchange (i-285,i-85)")
    elif (currentLocation == "amc" and index == 0):
      currentLocation = ""
      index = 0
      gameText = ""
      choiceText = ""
    elif (currentLocation == "The Convention" and index == 0):
      running = False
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
  lines = gameText.splitlines() or [gameText]
  for i, line in enumerate(lines):
    gameTextSurface = font.render(line, True, (0, 0, 0))
    screen.blit(gameTextSurface, (textBox.x + 10, textBox.y + 10 + i * font.get_height()))
  y_offset = 0
  for i, choice in enumerate(choiceText):
    sublines = choice.splitlines() or [choice]
    for j, sub in enumerate(sublines):
      color = (0, 0, 0) if i == index else (100, 100, 100)
      prefix = "> " if i == index and j == 0 else "  "
      surface = font.render(prefix + sub, True, color)
      screen.blit(surface, (decisionBox.x + 10, decisionBox.y + 10 + y_offset))
      y_offset += font.get_height()
  # Render images
  currentImage = imageDict.images[currentLocation]
  imageSurface = pygame.image.load(currentImage).convert_alpha()
  resizedImage = pygame.transform.scale(imageSurface, (imageBox.width, imageBox.height))
  screen.blit(resizedImage, imageBox.topleft)
  if (wizard.hat):
    wizardSurface = pygame.image.load(imageDict.images["wizardhat"]).convert_alpha()
  else:
    wizardSurface = pygame.image.load(imageDict.images["wizard"]).convert_alpha()
  resizedWizard = pygame.transform.scale(wizardSurface, (wizardBox.width, wizardBox.height))
  screen.blit(resizedWizard, wizardBox.topleft)
  # Stat box
  if (currentLocation == "home"):
    wizard.mana = 5;
    wizard.hat = False
    wizard.hp = 100
  else:
    pygame.draw.rect(screen, (220, 220, 220), statBox)
  pygame.draw.rect(screen, (255, 255, 255), statBox, 2)
  statTextSurface = font.render(("Mana: " + str(wizard.mana) + ", HP: " + str(wizard.hp)), True, (0, 0, 0))
  screen.blit(statTextSurface, (statBox.x + 10, statBox.y + 10))
  # Update display
  pygame.display.flip()
  FPS.tick(30)
pygame.quit
sys.exit()
