import pygame
import sys, os

if hasattr(sys, '_MEIPASS'):
    os.chdir(sys._MEIPASS)
else:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import playerLogic
import weapons
import backgroundLoader
import evilCat

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(100000)
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
bg = backgroundLoader.background()
backgroundDraw = None
hostility = False
player = playerLogic.Player(0, 500)   
Weapons = weapons.Weapons(player)
kitty = evilCat.evilCat(600, 475, 100000, 2.5, hostility)
book = pygame.image.load('Book.png')
bookRect = pygame.Rect( 450, 525, 35, 35)
bookD = pygame.transform.scale(book, (35, 35))
bookDraw = True
kittySpawn = False
Running = True
stabby = True
orc_List = []
Dead = False
lunge = True
attack = False
lungeCounter = 0
change = False
dialogue = True
orbital = True
downwardLunge = True
stab = True
stabbyCounter = 0
movement = True
backgroundState = 'School5'
gameFont = pygame.font.Font(None, 36)
currentSection = 'Message1'
text = None
maceCounter = 0
dialogueBox = pygame.image.load('dialogueBox.png').convert_alpha()
castleMusic = False
messageIndex = 0
message1 = [
    'System :- They are Both Dead',
    'System :- i cant belive they just died like that',
    'System :- and they left the bot army behind',
    'System :- army with thousands of bots',
    'System :- if someone evil got acess to that army',
    'System :- then we will have a big threat',
    'System :- we will destroy the army',
    'System :- but first look over there',
    'System :- RamAltman dropped a book when he died',
    'System :- go grab it',
    'System :- lets see what it has in it',
    'System :- ill read it for u and translate',
    'System :- cuz may not understand the language',
]

message2 = [
    'System :- let me appear in my physical form',
    'System :- lets see what secrets are in it'
]

message3 = [
    'System :- i found some intresting things in it',
    'System :- first of all ',
    'System :- it has the location of the ramStash',
    'System :- the place where all the ram is stored',
    'System :- that place is refered to as THE TOMB',
    'System :- other thing i found is a ability',
    'System :- there is a way',
    'System :- for you to get his ramshower ability',
    'System :- we will swap the ram with something else',
    'System :- like a fireball',
    'System :- lets go to THE TOMB first',
    'System :- get the ram',
    'System :- help the orc Kingdom',
    'System :- go right there should be a portal'
]

currentMessage = message1[0]
while Running:
    events = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LCTRL and dialogue == True:
                messageIndex += 1
                if currentSection == 'Message1' and messageIndex > len(message1) -1:
                    messageIndex = 0
                   # dialogue = False
                    movement = True
                    currentSection = 'Message2'
                if currentSection == 'Message2' and messageIndex > len(message2) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message3'
                if currentSection == 'Message3' and messageIndex > len(message3) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message4'
            if movement == True:                  
                if event.key == pygame.K_SPACE:
                    player.jump()  
                if event.key == pygame.K_a:
                    lunge = True
                    attack = True
                if event.key == pygame.K_d and maceCounter == 0:
                    Weapons.maceU = True
                if stab == True:
                    if event.key == pygame.K_w and stabby == False:
                        Weapons.stabShot(orc_List, player)
                        stabby = True

                if event.key == pygame.K_e and downwardLunge == True and player.y < 500:
                    Weapons.downwardLunge(player)
                    downwardLunge = False
        
    screen.fill((0, 0, 0))

    if dialogue == True and currentSection == 'Message1':
        currentMessage = message1[messageIndex]
    if dialogue == True and currentSection == 'Message2':
        currentMessage = message2[messageIndex]
    if dialogue == True and currentSection == 'Message3':
        currentMessage = message3[messageIndex]

    if stabby == True:
        stabbyCounter += 1
        if stabbyCounter > 25:
            stabby = False
            stabbyCounter = 0
    if Weapons.maceU == True:
    
        Weapons.mace(orc_List, player)
        maceCounter += 1
        downwardLunge = True
        if maceCounter >= 13 or Weapons.maceU == False: 
            Weapons.maceU = False
            maceCounter = 0

    key = pygame.key.get_pressed()
    text = gameFont.render(f"Health: {player.health}", True, (255, 255, 255))

    backgroundDraw = bg.draw(screen, backgroundState)

    if movement == True:
        player.move(key, backgroundState)
        player.playerDirection(key)

    if player.health <= 0:
        Dead = True

    if Dead == True:
        pass

    Weapons.update(player, orc_List)
    if dialogue == True:
            movement = False
        
    if lunge == True and attack == True:
        lunge = False
        lungeCounter = 0
        Weapons.spear(player)  

    if lunge == False:
        lungeCounter += 1
        Power = 20  
        
        if player.Direction == 'Right':
            player.x += Power
        if player.Direction == 'Left':
            player.x -= Power

    if lungeCounter >= 4:
        lunge = True
        lungeCounter = 0
        attack = False
    
    player.playerUpdate()
    if movement == True:
        if orbital == True:
            if key[pygame.K_s] and Weapons.orbitalStarted != True:
                Weapons.rod()
            if key[pygame.K_q]:
                Weapons.stabShot(orc_List, player)
    if kittySpawn == True:
        kitty.smartMove(player)
        kitty.update()
        kitty.attack(player)
        kitty.draw(screen)

    if bookDraw == True:
        screen.blit(bookD, (450, 525))

    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)

    pygame.draw.rect(screen, (0, 255, 0), bookRect, 2)

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))
    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)
