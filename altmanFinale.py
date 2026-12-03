import pygame
import sys, os

if hasattr(sys, '_MEIPASS'):
    os.chdir(sys._MEIPASS)
else:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import playerLogic
import weapons
import backgroundLoader
import RamAltman
import AiEnemy

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(100000)
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
bg = backgroundLoader.background()
move = False
RamThief = RamAltman.ramAltman(650, 400, move, 65, 175)
bigAi = AiEnemy.AiEnemy(500, 460, 140, 200, 400, 5)
aiHeight = 200
aiWidth = 140
aiY = 460

aiConfigs = [
    (50, 2.5),  (500, 2.7), (30, 2.2),  (300, 3.5), (400, 1.5),
    (100, 2.4), (507, 2.3), (150, 1.1), (600, 2.1), (700, 2.9),
    (750, 1.9), (244, 3.5), (124, 3.4), (470, 3.1), (290, 2.0),
    (550, 1.8), (215, 1.6), (703, 2.4), (740, 1.4), (660, 4.0),
]

allAi = []
aiSpawns = []
aiWaves = 0
AiSpawnAll = False
waves = False
newSpawn = True
for x, speed in aiConfigs:
    allAi.append(AiEnemy.AiEnemy(x, aiY, aiWidth, aiHeight, 400, speed))
    aiSpawns.append(False)

RamThiefSpawn = False
RamThiefSpawned = False
RamThiefHostility = False
backgroundDraw = None
player = playerLogic.Player(0, 500)   
Weapons = weapons.Weapons(player)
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
backgroundState = 'FactoryDestroyed'
gameFont = pygame.font.Font(None, 36)
currentSection = 'Message1'
text = None
maceCounter = 0
messageIndex = 0
dialogueBox = pygame.image.load('dialogueBox.png').convert_alpha()
castleMusic = False
bgChange = True
hostility = True
aiHasSpawned = False
allDead = True
enteranceRect = pygame.Rect(420, 380, 100, 150)
roomRect = pygame.Rect(570, 215, 199, 450)

message1 = [
    'ok its destroyed u can move on now ',
    'move Right'
]

message2 = [
    'hey look its a school',
    'we should go inside',
    'schools have dedicated rooms for computers',
    'ram altman and his bots must be inside',
    'tryna steal ram from computers',
    'we must go inside and eliminate him ',
    'before he hurts someone',
    'go to the enterance and press G'
]

message3 = [
    'there it is the room with all the computers ',
    'ram altman is hopefully also here',
    'so we can end this all right now'
]

message4 = [
    'there look at him still stealing ram from computers',
    'we must stop him at all cost and end this ramagetthon'
]

message5 = [
    'SYSTEM = if he uses RamShower little innocent kids will Die',
    'RamAltman = I may be a Ramthief but im not a monster',
    'RamAltman = I will not use my power to Hurt innocent Kids',
    'RamAltman = also my bots should be enough to defeat you ',
    'AiBot = Use the RamShower our priority is Ram',
    'AiBot = these pathetic little lives dont matter to us',
    'RamAltman = no i wont use it i am not a Monster',
    'RamAltman = now Attack him Call Reinforcements',
    'RamAltman = this is the end of him today',
    'RamAltman = Show him our real power',
    'RamAltman = Call every AIBot we have atleast 1000 bots',
    'RamAltman = your Wish is my command Sir'
]

message6 = [
    'RamAltman = you cant defeat me',
    'RamAltman = Whenever im about to die i can teleport',
    'RamAltman = imma go loot other rooms and dont follow me',
    'RamAltman = u got biggerthings to worry about than to follow me'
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

                if currentSection == 'Message1' and messageIndex > 1:
                    messageIndex = 0
                    currentSection = 'Message2'
                    dialogue = False
                    movement = True
                if currentSection == 'Message2' and messageIndex > 7:
                    messageIndex = 0
                    currentSection = 'Message3'
                    dialogue = False
                    movement = True
                if currentSection == 'Message3' and messageIndex > 2:
                    messageIndex = 0
                    currentSection = 'Message4'
                    dialogue = False
                    movement = True
                if currentSection == 'Message4' and messageIndex > 1:
                    messageIndex = 0
                    currentSection = 'Message5'
                    dialogue = False
                    movement = True
                if currentSection == 'Message5' and messageIndex > 11:
                    messageIndex = 0
                    currentSection = 'Message6'
                    dialogue = False
                    movement = True
                if currentSection == 'Message6' and messageIndex > 3:
                    messageIndex = 0
                    currentSection = 'Message7'
                    dialogue = False
                    movement = True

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

                if backgroundState == 'School2' and player.playerRect.colliderect(enteranceRect) and event.key == pygame.K_g:
                    backgroundState = 'School3'
                    player.x = 0
                if backgroundState == 'School3' and player.playerRect.colliderect(roomRect) and event.key == pygame.K_g:
                    backgroundState = 'School4'
                    player.x = 0

    screen.fill((0, 0, 0))
    print(player.x, player.y)
    if dialogue == True and currentSection == 'Message1':
        currentMessage = message1[messageIndex]
    if dialogue == True and currentSection == 'Message2':
        currentMessage = message2[messageIndex]
    if dialogue == True and currentSection == 'Message3':
        currentMessage = message3[messageIndex]
    if dialogue == True and currentSection == 'Message4':
        currentMessage = message4[messageIndex]
    if dialogue == True and currentSection == 'Message5':
        currentMessage = message5[messageIndex]
    if dialogue == True and currentSection == 'Message6':
        currentMessage = message6[messageIndex]
    if dialogue == True and movement == True:
        movement = False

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

# ENEMY SPAWNING ------------------------------------------------------------------------------------------------------------------------------------------------
    if backgroundState == 'School4' and RamThiefSpawned == False:
        RamThiefSpawn = True
        RamThiefSpawned = True
        bgChange = False
# ---------------------------------------------------------------------------------------------------------------------------------------------------
# the background section
    if bgChange == True:

        if backgroundState == 'FactoryDestroyed':
            if player.x > 750: 
                backgroundState = 'School1'
                player.x = 0
            if player.x < 0:
                player.x = 0

        if backgroundState == 'School1':
            if player.x > 750:
                backgroundState = 'School2'
                player.x = 0
            if player.x < 0:
                backgroundState = 'FactoryDestroyed'
                player.x = 750

        if backgroundState == 'School2':
            if currentSection == 'Message2' and dialogue == False:
                dialogue = True
            if player.x > 750:
                player.x = 750
            if player.x < 0:
                backgroundState = 'School1'
                player.x = 750

        if backgroundState == 'School3':
            if currentSection == 'Message3' and dialogue == False:
                dialogue = True
            if player.x > 750:
                player.x = 750
            if player.x < 0:
                backgroundState = 'School2'
                player.x = 430

        if backgroundState == 'School4':
            if currentSection == 'Message4' and dialogue == False:
                dialogue = True
            if player.x > 750:
                player.x = 750
            if player.x < 0:
                backgroundState = 'School3'
                player.x = 570


    if bgChange == False:
        if player.x > 750:
            player.x = 750
        if player.x < 0:
            player.x = 0

# -------------------------------------------------------------------------------------------------------------------------------------------------------------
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

    if waves == True:
        if allDead == True:
            if aiWaves < 10: 
                AiSpawnAll = True
                aiWaves += 1
            else:
                waves = False
                aiWaves = 0
                dialogue = True  

    if RamThiefSpawn == True:
        RamThief.update()
        RamThief.powerPunch(player)
        RamThief.restrict()
        RamThief.draw(screen, gameFont)
        if RamThief.health <= 0:
            RamThiefHostility = False
            RamThiefSpawn = False
            RamThiefSpawned = False
            bgChange = True

    if AiSpawnAll:
        for i in range(len(allAi)):
            aiSpawns[i] = True
        AiSpawnAll = False

    allDead = not any(aiSpawns)
    for i, ai in enumerate(allAi):
        if aiSpawns[i]:
            if ai.health <= 0:
                aiSpawns[i] = False
                ai.reset()
                if ai in orc_List:
                    orc_List.remove(ai)
            else:
                ai.approach(player, hostility)
                ai.attack(player, hostility)
                ai.update()
                ai.Draw(screen)
                if ai not in orc_List:
                    orc_List.append(ai)

    player.playerUpdate()
    if movement == True:
        if orbital == True:
            if key[pygame.K_s] and Weapons.orbitalStarted != True:
                Weapons.rod()
            if key[pygame.K_q]:
                Weapons.stabShot(orc_List, player)


    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))
    screen.blit(text, (20, 20))
   # pygame.draw.rect(screen, (0, 255, 0), enteranceRect, 2)
   # pygame.draw.rect(screen, (0, 255, 0), roomRect, 2)
    pygame.display.flip()
    clock.tick(60)