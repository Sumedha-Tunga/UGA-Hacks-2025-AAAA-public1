import pygame
import sys
import random
import imageDict
import wizard
from pygame.locals import *
pygame.init()
# Set up and start music and button press sound
pygame.mixer.music.load("atlanta.mp3")
pygame.mixer.music.set_volume(0.25)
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
      gameText = ("""Hello Young Wizard, you have mysteriously
appeared in the modern world and are on a 
journey to reach THE Convention in the Lost City 
of Atlanta. Ahead of you lie 2 choices.""")
      choiceText = ("Use 5 mana and reduce HP to 1 to teleport to\nAthen's Ben Epps Airport to fly a plane to Atlanta's\n"
      "Hartsfield-Jackson International Airport", "Walk all the way to the AMC Theatre in Bethlehem")

    elif (currentLocation == "home" and index == 1):
      running = False

    elif (currentLocation == "Sanford Stadium" and index == 0):
      currentLocation = "airport"
      index = 0
      wizard.mana = 0
      wizard.hp = 1
      gameText = ("You have flown into Atlanta's Hartsfield-Jackson"
      "\nInternational Airport.")
      choiceText = ("Take a car to THE Convention", "Walk all the way to the GWCC")

    elif (currentLocation == "airport" and index == 0):
      day = random.randint(0, 100)
      if (day < 5):
        currentLocation = "GWCC Day"
      else:
        currentLocation = "GWCC Night"
      index = 0
      traffic = random.randint(0, 100)
      if (traffic < 5):
        gameText = """You drive to THE Convention using inner roads
and make it to THE Convention within 20 minutes
and have a great time. YOU WIN!"""
        choiceText = ("Exit",)
      else:
        currentLocation = "Traffic"
        gameText = "You take an exit because the inner roads to the"
        "\nconvention center are blocked off, but the route"
        "\ngets you SO STUCK in I-75/I-85 merger traffic that"
        "\nyou miss THE Convention altogether. YOU LOSE."
        choiceText = ("Exit",)

    elif (currentLocation == "airport" and index == 1):
      index = 0
      night = random.randint(0, 100)

      if (night < 5):
        currentLocation = "GWCC Day"
        gameText = "You walk to THE Convention and have an amazing\ntime before heading back to your world. YOU WIN!"
        choiceText = ("Exit",)

      else:
        currentLocation = "Dark Alley"
        gameText = "You head off in the wrong direction because your\nmap was upside down and it was dark out,\nmaking you miss THE Convention. YOU LOSE!"
        choiceText = ("Exit",)

    elif (currentLocation == "Sanford Stadium" and index == 1):
      currentLocation = "amc"
      index = 0
      gameText = "You watch a Harry Potter movie and are deeply\ndissapointed at humans' knowledge of wizard\nhistory."
      choiceText = ("Use 3 Mana to teleport to the Gwinnett Place Mall", "Use 1 Mana to spawn in 3 friends and a car\n"
      "with a valid GA license plate on it", "Hitchhike down US-29 until Tom-Moreland\nInterchange (i-285,i-85)")
      mall = random.randint(0, 100)

    elif (currentLocation == "amc" and index == 0):

      if (mall < 50):
        currentLocation = "Starcourt Mall"
        index = 0
        gameText = "You have an excellent time at the mall, however you\nmiss the convention. YOU LOSE"
        choiceText = ("Exit",)

      else:
        currentLocation = "Gwinnett Place Mall"
        index = 0
        gameText = "You have reached the (now abandoned) Gwinnett Place Mall"
        choiceText = ("Use 1 mana to teleport to the ATL airport","Walk to an xpress atl bus stop in Dacula, Georgia")

    elif (currentLocation == "Gwinnett Place Mall" and index == 0):
      currentLocation = "airport"
      index = 0
      wizard.mana = 0
      wizard.hp = 1
      gameText = ("You have teleported into Atlanta's Hartsfield-Jackson\nInternational Airport.")
      choiceText = ("Take a car to THE Convention", "Walk all the way to the GWCC")

      if (currentLocation == "airport" and index == 0):
        day = random.randint(0, 100)
        if (day < 10):
          currentLocation = "GWCC Day"
        else:
          currentLocation = "GWCC Night"
        index = 0
        traffic = random.randint(0, 100)
        if (traffic < 45):
          gameText = "You drive to THE Convention using inner roads
          "\nand make it to THE Convention within 20 minutes 
          "\nand have a great time. YOU WIN!"
          choiceText = ("Exit",)
        else:
          currentLocation = "Traffic"
          gameText = "You take an exit because the inner roads to the"
          "\nconvention center are blocked off, but the route"
          "\ngets you SO STUCK in I-75/I-85 merger traffic that"
          "\nyou miss THE Convention altogether. YOU LOSE."
          choiceText = ("Exit",)

      elif (currentLocation == "airport" and index == 1):
        index = 0
        night = random.randint(0, 100)

        if (night < 5):
          currentLocation = "GWCC Day"
          gameText = "You walk to THE Convention and have an amazing\ntime before heading back to your world. YOU WIN!"
          choiceText = ("Exit",)

        else:
          currentLocation = "Dark Alley"
          gameText = "You head off in the wrong direction because your\nmap was upside down and it was dark out,\nmaking you miss THE Convention. YOU LOSE!"
          choiceText = ("Exit",)

    elif (currentLocation == "Gwinnett Place Mall" and index == 1):
      currentLocation = "Dacula"
      index = 0
      gameText = "You wait at the bus stop and get on an Xpress ATL\nbus that takes you to Emory. At Emory, you\nperform a magic show for the students there."
      choiceText = ("A student from Emory hears about your journey\nand is so impressed by your magic show he offers "
      "to give you a ride to THE Convention",)

      if (currentLocation == "Dacula" and index == 0):
        index = 0

        # veryTraffic = random.randint(0, 100)
        veryTraffic = 90
        if (veryTraffic < 75):
          currentLocation = "GWCC Night"
          gameText = "There is enough traffic to where you and the \nEmory kid make it to THE Convention for the last\n20 minutes of it, very disappointing win."
          choiceText = ("Exit",)
        else:
          currentLocation = "GWCC Night"
          gameText = "There is ABSOLUTELY NO TRAFFIC\nWHATSOEVER SOMEWAY SOMEHOW and\nyou guys make it to THE Convention, YOU WIN."
          choiceText = ("Exit",)

    elif (currentLocation == "amc" and index == 1):
      wizard.mana = 4
      currentLocation = "US-29"
      index = 0
      gameText = "You get pulled over by the police and are forced\nto ditch the car outershell."
      choiceText = ("Use 1 mana to spawn in an auto-rickshaw",)

    elif (currentLocation == "US-29" and index == 0):

      auto = random.randint(0, 100)
      if (auto > 75):
        currentLocation = "GWCC Day"
        index = 0
        gameText = "Fortunately, the driver is able to understand\nyou and you reach the convention and have an amazing\ntime before heading back to your world. YOU WIN!"
        choiceText = ("Exit",)

      else:
        currentLocation = "Miami Beach Convention Center"
        index = 0
        gameText = "The driver misunderstands you thinking you said\nAgartala instead of Atlanta and takes you to Miami YOU LOSE"
        choiceText = ("Exit",)

    elif (currentLocation == "amc" and index == 2):
      mall = random.randint(0, 100)
      print(currentLocation, index)
      hh = random.randint(0, 100)
      if (hh < 33):
        currentLocation = "Spaghetti Junction"
        gameText = "A stranger picked you up! But now you guys are getting close to the Tom Moreland Interchange and traffic's getting bad."
        choiceText = ("Use 1 mana to turn the entirety of the Tom Moreland Interchange into actual spaghetti", "Offer 1 HP for the guy to take you to the GWCC")
      else:
        currentLocation = "Dark Alley"
        gameText = """No one wanted to pick you up, so you 
get stranded at the AMC Bethlehem, 
YOU LOSE."""
        choiceText = ("Exit",)

    elif (currentLocation == "Spaghetti Junction" and index == 0):
      currentLocation = "Dark Alley"
      index = 0
      wizard.mana -= 1
      print(currentLocation, index)
      gameText = "You guys were actually barely on the interchange \nwhen you turned it into spaghetti, \nso y'all are stuck in a HUGE pile of spaghetti that \nWILL take multiple days to clean up, YOU LOSE."
      choiceText = ("Exit",)

    elif (currentLocation == "Spaghetti Junction" and index == 1):
      wizard.hp -= 1
      nice = random.randint(0, 100)

          if (nice < 50):
            currentLocation = "GWCC Night"
            index = 0
            gameText = "The stranger accepts your HP and agrees to take you all they way to THE Convention, but you guys are so stuck in traffic that you only manage to make it to THE Convention for the last 20 minutes of it, very disappointing win."
            choiceText = ("Exit",)

          else:
            currentLocation = "Sanford Stadium"
            index = 0
            gameText = "The stranger throws your hp out the window and YOU get fined for littering on the highway, but because you're broke, you end up being teleported back to Sanford Stadium, which results in you missing THE Convention, YOU LOSE."
            choiceText = ("Exit",)

      else:
        currentLocation = "Dark Alley"
        gameText = """No one wanted to pick you up, so you 
get stranded at the AMC Bethlehem, 
YOU LOSE."""
        choiceText = ("Exit",)

    elif (currentLocation == "Miami" and index == 0):
      running = False
    elif (currentLocation == "Miami Beach Convention Center" and index == 0):
      running = False
    elif (currentLocation == "Dark Alley" and index == 0):
      running = False
    elif (currentLocation == "Traffic" and index == 0):
      running = False
    elif (currentLocation == "Starcourt Mall" and index == 0):
      running = False
    elif (currentLocation == "GWCC Night" and index == 0):
      running = False
    elif (currentLocation == "GWCC Day" and index == 0):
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
    wizard.mana = 5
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
