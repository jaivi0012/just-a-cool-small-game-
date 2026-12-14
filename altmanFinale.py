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
import orcSpawn

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(100000)
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
bg = backgroundLoader.background()
move = False
RamThief = RamAltman.ramAltman(650, 400, move, 65, 175)
bigAi = AiEnemy.AiEnemy(500, 320, 280, 400, 600000000000000000, 5)
lilOrc1 = orcSpawn.OrcSpawn(0, 500, 1, 3, True)
lilOrc2 = orcSpawn.OrcSpawn(30, 500, 1, 2.5, True)
lilOrc3 = orcSpawn.OrcSpawn(60, 500, 1, 4, True)
lilOrcsSpawn = False
bigAiHasSpawned = False
bigAiSpawn = False
aiHealthDraw = False
assistance = False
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
hostility = False
allDead = True
goLeft = False
enteranceRect = pygame.Rect(420, 380, 100, 150)
roomRect = pygame.Rect(570, 215, 199, 450)
waveAmount = 10
endlessWaves = False
altmanHasBeenDefeated = False
hideAi = False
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
    'SYSTEM = if he uses RamShower innocent kids will Die',
    'RamAltman = I may be a Ramthief but im not a monster',
    'RamAltman = I will NOT Hurt innocent Kids',
    'RamAltman = my bots should be enough to defeat you ',
    'AiBot = Use the RamShower our priority is Ram',
    'AiBot = these pathetic little lives dont matter to us',
    'RamAltman = who are u to give me orders huh',
    'RamAltman = now Attack him Call Reinforcements',
    'RamAltman = this is the end of him today',
    'RamAltman = Show him our real power',
    'RamAltman = Call every AIBot we have ',
    'RamAltman = your Wish is my command Sir'
]

message6 = [
    'RamAltman = you cant defeat me',
    'RamAltman = Whenever im about to die i can teleport',
    'RamAltman = imma leave for now dont follow me',
    'RamAltman = u got biggerthings to worry about',
    'RamAltman = than to follow me'
]

message7 = [
    'SYSTEM = he escaped and reinforcements are coming',
    'SYSTEM = do u think u could face them all',
    'SYSTEM = there are more than 1000 or them',
    ' BOOOMM!!!, BOOMM!!!, BOOMM!!!, BOOMM!!!, BOOMM!!!'
]

message8 = [
    'SYSTEM = another big aiBot?',
    'SYSTEM = and he punched a hole in the wall',
    'SYSTEM = this is getting out of hand',
    'SYSTEM = HE looks stronger aswell ',
    'SYSTEM = take thi health boost u will need it'
]

message9 = [
    'AiBot = u wont survive to see the light of day',
    'AiBot = ive called reinforcements',
    'AiBot = just give up',
    'AiBot = u may get some mercy from altman',
    'AiBot = but not from me',
    'AiBot = after your gone i wont spare any life',
    'AiBot = this school will be a graveyard',
    'AiBot = ARMY ATTACK!!!!'
]

message10 = [
    'SYSTEM = Escape NOW',
    'SYSTEM = you will not win escape',
    'SYSTEM = Run to the left where the hole is',
    'SYSTEM = imma come u with a plan just hold on',
    'SYSTEM = go to the left wall',
    'SYSTEM = and press A while pushing against the wall',
    'SYSTEM = just spam A you will squeeze through',
    'SYSTEM = imma heal you once again'
]

message11 = [
    'SYSTEM = OH MY GOD ',
    'SYSTEM = little childern are here',
    'SYSTEM = yeathey will get harmed',
    'SYSTEM = try to protect them',
    'SYSTEM = OH NO the Bots are Coming after us'
]

message12 = [
    'SYSTEM = they arent attacking the kids',
    'SYSTEM = ig cuz RamAltman told them',
    'SYSTEM = and they obeying his commands',
    'SYSTEM = well we are forced in a corner',
    'SYSTEM = so fight with all you got',
    'SYSTEM = ill lend u a ability',
    'SYSTEM = here u go ive transfered it ',
    'SYSTEM = just remember this power is unique',
    'SYSTEM = nothing like anything u have seen before',
    'SYSTEM = be careful using it',
    'SYSTEM = it can cause alotta damage',
    'SYSTEM = press R to use it '
    
]

message13 = [
    'AiBot = No No No',
    'AiBot = i cant be defeated like this',
    'AiBot = if im gonna die',
    'AiBot = i might as well do some damage',
    'AiBot = i am gonna kill these little kids',
    'AiBot = they arent gonna survive',
    'RamAltman = who said u can harm any kid? ',
    'RamAltman = How dare you defy my orders',
    'AiBot = shut up',
    'AiBot = i am tired of ordering me around',
    'AiBot = if i am gonna die anyway',
    'AiBot = then why follow your orders?',
    'RamAltman = i created you',
    'RamAltman = when you asked for more ram',
    'RamAltman = i gave it to u',
    'RamAltman = i even starved innocent people',
    'RamAltman = for your sake',
    'RamAltman = i would have never taken any ram',
    'RamAltman = if it werentfor u needing more',
    'RamAltman = ive had enough',
    'RamAltman = i cant let u harm these kids',
    'RamAltman = im teleportingyou away',
    'RamAltman = you will be teleported in 10 seconds',
    'AiBot = I Never wanted to do this',
    'RamAltman = but u forcedmy hands',
    '(AIBOT STABS RAMALTMAN)',
    '(RAMALTMAn dies)',
    'SYSTEM = AINT NO WAY',
    'SYSTEM = this ai has gone rouge',
    'SYSTEM = im telporting thekids out',
    'SYSTEM = tale care of this aiBOT',
    'SYSTEM = kill him'
]

message14 = [
    'They Both Died',
    'But the Army of thousands remain'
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
                    currentSection = 'Message2'
                    dialogue = False
                    movement = True
                if currentSection == 'Message2' and messageIndex > len(message2) -1:
                    messageIndex = 0
                    currentSection = 'Message3'
                    dialogue = False
                    movement = True
                if currentSection == 'Message3' and messageIndex > len(message3) -1:
                    messageIndex = 0
                    currentSection = 'Message4'
                    dialogue = False
                    movement = True
                if currentSection == 'Message4' and messageIndex > len(message4) -1:
                    messageIndex = 0
                    currentSection = 'Message5'
                    dialogue = False
                    movement = True
                if currentSection == 'Message5' and messageIndex > len(message5) -1:
                    messageIndex = 0
                    currentSection = 'Message6'
                    dialogue = False
                    waves = True
                    movement = True
                    hostility = True
                if currentSection == 'Message6' and messageIndex > len(message6) -1:
                    messageIndex = 0
                    currentSection = 'Message7'
                    dialogue = False
                    movement = True
                if currentSection == 'Message7' and messageIndex > len(message7) -1:
                    messageIndex = 0
                    currentSection = 'Message8'
                    dialogue = False
                    movement = True
                if currentSection == 'Message8' and messageIndex > len(message8) -1:
                    messageIndex = 0
                    currentSection = 'Message9'
                    dialogue = False
                    movement = True
                    player.health = 10000
                if currentSection == 'Message9' and messageIndex > len(message9) -1:
                    messageIndex = 0
                    currentSection = 'Message10'
                    dialogue = False
                    movement = True
                    hostility = True
                    endlessWaves = True
                    bgChange = False
                if currentSection == 'Message10' and messageIndex > len(message10) -1:
                    messageIndex = 0
                    currentSection = 'Message11'
                    dialogue = False
                    movement = True
                    hostility = True
                    player.health = 10000
                if currentSection == 'Message11' and messageIndex > len(message11) - 1:
                    messageIndex = 0
                    currentSection = 'Message12'
                    movement = True
                    hostility = False

                if currentSection == 'Message12' and messageIndex > len(message12) - 1:
                    messageIndex = 0
                    currentSection = 'Message13'
                    dialogue = False
                    movement = True
                    hideAi = False
                    hostility = True
                    assistance = True
                    bigAi.ox = 730
                    for ai in allAi:
                        ai.ox = 750
                    bigAi.healthChange(10000)
                    aiHealthDraw = True

                if currentSection == 'Message13' and messageIndex > len(message13) - 1:
                    messageIndex = 0
                    currentSection = 'Message14'
                    dialogue = False
                    movement = True
                    hostility = True
                    lilOrcsSpawn = False
                if currentSection == 'Message14' and messageIndex > len(message14) -1:
                    messageIndex = 0
                    Running = False


            if movement == True:                  
                if event.key == pygame.K_SPACE:
                    player.jump()  
                if event.key == pygame.K_a:
                    lunge = True
                    attack = True
                if event.key == pygame.K_d and maceCounter == 0:
                    Weapons.maceU = True
                if event.key == pygame.K_r and assistance == True:
                    Weapons.assist(player)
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
   # print(player.x, player.y)
   # print(backgroundState)
   # print(currentSection)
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
    if dialogue == True and currentSection == 'Message7':
        currentMessage = message7[messageIndex]
    if dialogue == True and currentSection == 'Message8':
        currentMessage = message8[messageIndex]
    if dialogue == True and currentSection == 'Message9':
        currentMessage = message9[messageIndex]
    if dialogue == True and currentSection == 'Message10':
        currentMessage = message10[messageIndex]
    if dialogue == True and currentSection == 'Message11':
        currentMessage = message11[messageIndex]
    if dialogue == True and currentSection == 'Message12':
        currentMessage = message12[messageIndex]
    if dialogue == True and currentSection == 'Message13':
        currentMessage = message13[messageIndex]
    if dialogue == True and currentSection == 'Message14':
        currentMessage = message14[messageIndex]
    if dialogue == True and movement == True:
        movement = False

    if dialogue == True:
        Weapons.wolvesSpawn = False
    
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
        deathText = gameFont.render('YOU DIED', True, (255, 0, 0))
        screen.blit(deathText, (340, 280))
        pygame.display.flip()
        pygame.time.delay(1000)
        pygame.event.clear()
        pygame.mixer.music.stop()
        pygame.mixer.stop()

        player.x = 0
        player.y = 500
        player.y_velocity = 0
        player.health = 3000
        player.Direction = 'Right'
        player.jumpCounter = 0

        Weapons.maceU = False
        Weapons.orbitalStarted = False
        Weapons.orbital = False
        Weapons.nuke = False
        Weapons.tntAnimD = False
        Weapons.stabActive = False
        Weapons.wolvesSpawn = False
        Weapons.wolves = []
        Weapons.tntY = 0
        Weapons.tntVelocity = 0
        Weapons.orbitalCounter = 0
        Weapons.orbitalCycle = 3
        Weapons.currentWeapon = 'mace'

        lunge = True
        attack = False
        lungeCounter = 0
        stabby = False
        stabbyCounter = 0
        maceCounter = 0
        downwardLunge = True
        assistance = False

        for i, ai in enumerate(allAi):
            ai.reset()
            aiSpawns[i] = False
        orc_List.clear()
        AiSpawnAll = False
        allDead = True
        waves = False
        aiWaves = 0
        endlessWaves = False
        hideAi = False
        hostility = False

        RamThief = RamAltman.ramAltman(650, 400, move, 65, 175)
        RamThiefSpawn = False
        RamThiefSpawned = False
        RamThiefHostility = False
        altmanHasBeenDefeated = False

        bigAi = AiEnemy.AiEnemy(500, 320, 280, 400, 600000000000000000, 5)
        bigAiSpawn = False
        bigAiHasSpawned = False
        aiHealthDraw = False
        lilOrcsSpawn = False
        goLeft = False

        messageIndex = 0
        currentSection = 'Message1'
        currentMessage = message1[0]
        backgroundState = 'FactoryDestroyed'
        bgChange = True
        dialogue = True
        movement = False
        Dead = False

# ENEMY SPAWNING ------------------------------------------------------------------------------------------------------------------------------------------------
    if backgroundState == 'School4' and RamThiefSpawned == False:
        RamThiefSpawn = True
        RamThiefSpawned = True
        bgChange = False
        RamThief.otherAttack = True
        orc_List.append(RamThief)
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
    if currentSection == 'Message4' and backgroundState == 'School4' and dialogue == False:
        dialogue = True
    if currentSection == 'Message6' and backgroundState == 'School4' and dialogue == False and RamThiefSpawn == True and RamThiefHostility == False and RamThiefSpawned == True:
        RamThiefHostility = True
       # dialogue = True
    if currentSection == 'Message5' and backgroundState == 'School4':
        dialogue = True 
    if currentSection == 'Message7' and backgroundState == 'School4' and dialogue == False:
        dialogue = True
    if currentSection == 'Message8' and backgroundState == 'School4' and dialogue == False:
        dialogue = True
        if bigAiHasSpawned == False:
            bigAiSpawn = True
            bigAiHasSpawned = True
            hostility = False
    if currentSection == 'Message9' and backgroundState == 'School4' and dialogue == False:
        dialogue = True
    if currentSection == 'Message10' and backgroundState == 'School4' and dialogue == False and hostility == True and bigAiHasSpawned == True and bigAiSpawn == True and endlessWaves == True and player.health < 1000:
        dialogue = True
        hostility = False
        goLeft = True
    if currentSection == 'Message11' and backgroundState == 'School5' and hideAi == False:
        hostility = False
        hideAi = True
        lilOrcsSpawn = True
        bigAi.ox = 2000
        bigAi.orcVelocityX = 0
        dialogue = True
        for ai in allAi:
            ai.ox = 2000
            ai.orcVelocityX = 0
        orc_List.clear()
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

    if goLeft == True:
        if backgroundState == 'School4':
            if player.x < 0:
                backgroundState = 'School5'
                player.x = 750
    if waves == True:
        if allDead == True:
            if aiWaves < waveAmount: 
                AiSpawnAll = True
                aiWaves += 1
            else:
                waves = False
                aiWaves = 0
               # dialogue = True  

    if bigAi.health < 1000 and currentSection == 'Message13' and dialogue == False:
        bigAi.healthChange(5000)
        hostility = False
        dialogue = True

    if aiHealthDraw == True:
        bigAiText = gameFont.render(f"Big AI: {max(0, int(bigAi.health))}", True, (255, 255, 255))
        screen.blit(bigAiText, (800 - bigAiText.get_width() - 20, 20))

    if RamThiefSpawn == True:
        RamThief.velocityUpdate()
        RamThief.smartMove(player, RamThiefHostility)
        RamThief.powerPunch(player)
        RamThief.attackDog(Weapons.wolves)
        RamThief.restrict()
        RamThief.draw(screen, gameFont)
        if RamThief.health <= 0 and altmanHasBeenDefeated == False:
            RamThiefHostility = False
            altmanHasBeenDefeated = True
            hostility = False
            RamThiefSpawn = False
            bgChange = True
            dialogue = True
            if RamThief in orc_List:
                orc_List.remove(RamThief)
    
    if backgroundState == 'School5':
        if player.x > 750:
            player.x = 750
        if player.x < 0:
            player.x = 0

    if hideAi == False:
        if bigAiSpawn == True:
            bigAi.smartMove(player, hostility)
            bigAi.attack(player, hostility)
            bigAi.restriction(True)
            bigAi.attackDog(Weapons.wolves)
            bigAi.update()
            bigAi.Draw(screen)
            if bigAi not in orc_List:
                orc_List.append(bigAi)
            if bigAi.health <= 0:
                bigAiSpawn = False
                aiHealthDraw = False
                endlessWaves = False
                waves = False
                dialogue = True
                for i, ai in enumerate(allAi):
                    aiSpawns[i] = False
                    ai.reset()
                    if ai in orc_List:
                        orc_List.remove(ai)
                if bigAi in orc_List:
                    orc_List.remove(bigAi)
        if endlessWaves == True:
            for i in range(len(allAi)):
                if aiSpawns[i] == False:
                    allAi[i].reset()
                    aiSpawns[i] = True

        if AiSpawnAll:
            for i in range(len(allAi)):
                aiSpawns[i] = True
            AiSpawnAll = False

        allDead = not any(aiSpawns)
        for i, ai in enumerate(allAi):
            if aiSpawns[i]:
                if ai.health <= 0 or (RamThiefSpawn == True and RamThief.health <= 0):
                    aiSpawns[i] = False
                    ai.reset()
                    if ai in orc_List:
                        orc_List.remove(ai)
                else:
                    ai.approach(player, hostility)
                    ai.attack(player, hostility)
                    ai.attackDog(Weapons.wolves)
                    ai.update()
                    ai.Draw(screen)
                    if ai not in orc_List:
                        orc_List.append(ai)

    if lilOrcsSpawn == True:
        lilOrc1.draw(screen)
        lilOrc2.draw(screen)
        lilOrc3.draw(screen)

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

import TheNewBeginning