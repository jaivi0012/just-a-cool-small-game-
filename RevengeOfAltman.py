import pygame
import sys, os

if hasattr(sys, '_MEIPASS'):
    os.chdir(sys._MEIPASS)
else:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import playerLogic
import weapons
import backgroundLoader
import rain
import ramShower
import RamAltman
import AiEnemy
import phaseBreak

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(100000)
screen = pygame.display.set_mode((800, 600))
rain_sound = pygame.mixer.Sound("Sounds/rain.ogg")
tp = phaseBreak.teleport(400, 250)
clock = pygame.time.Clock()
bg = backgroundLoader.background()

guardianAi = AiEnemy.AiEnemy(400, 400, 240, 300, 20000, 3)

guardAiSpawn = False
guardAihasSpawned = False

move = False
ramThiefSpawn = False
ramThiefHasSpawned = False
RamThief = RamAltman.ramAltman(650, 50, move, 65, 175)
RamThief.healthChange(20)
backgroundDraw = None
player = playerLogic.Player(0, 500)  
ram_Shower = ramShower.RamShower(800, 600, obj_amount=30, size=(50, 60)) 
Weapons = weapons.Weapons(player)
rain = rain.RainSystem(800, 600)
portalRect = pygame.Rect(350, 425, 100, 150)
hostility = True
messageIndex = 0
RamAttack = False
AltmanAttack = False
AltmanHasSpawned = False
AltmanSpawn = False
consent = False
rainSound = True
Running = True
stabby = False
Rain = False
orc_List = []
Dead = False
lunge = True
attack = False
ramRain = False
lungeCounter = 0
change = False
dialogue = True
orbital = False
downwardLunge = True
teleport = False
stab = False
stabbyCounter = 0
movement = True
bgChange = True
tpCounter = 0
aiRestriction = False
backgroundState = 'Mountain10'
gameFont = pygame.font.Font(None, 36)
currentSection = 'Message1'
text = None
hasTeleported = False
maceCounter = 0
dialogueBox = pygame.image.load('dialogueBox.png').convert_alpha()
castleMusic = False
allDead = False
portalAppear = False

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

message1 = [
    'The Data centre has been destroyed',
    'and it has disappeared',
    'a portal has appeared in its place',
    'ENTER THE PORTAL'
]

message2 = [
    'That portal led u back down the mountain',
    'u should go back',
    'but there is no one to give u directions',
    'lets just move right',
    'cant be that bad',
    'Right?',
    'Righttt....????'
]

message3 = [
    'RamAltman :- you are making a big mistake',
    'RamAltman :- return now at once',
    'RamAltman :- these ai bots',
    'RamAltman :- will bring good things',
    'RamAltman :- all they need is a lil ram',
    'RamAltman :- so return at once',
    'RamAltman :- also u will not find',
    'RamAltman :- any usable ram here',
    'RamAltman :- its modified ram',
    'RamAltman :- it cant be eaten',
    'RamAltman :- i cant defeat u for now',
    'RamAltman :- neither will i stop you',
    'RamAltman :- but my bots will',
    'its the system talking',
    'this guy talks to much',
    'im tired of his yappin',
    'just stab him outta the sky (go near press W)'
]

message4 = [
    'thank god he is gone ',
    'he was so annoying',
    'and what is this front door',
    'how does one even enter it',
    'dont worry ill help u',
    'ill givie u a teleportation spell',
    'just teleport in',
    'u will mess it up ill use it for u ',
    'just give consent',
    'by jumping as high as u can '
]

consentMsg = [
    'Thanks for the consenting ',
    'ill begin now'
]

spell = [
    'SDEFEW CAT AFSG CASEOH ASDVS',
    'DFAS PASA ASDCX WOOF AEFSVSD',
    'FORBIDDEN TECHNIQUE',
    'PHASE BREAK'
]

message5 = [
    'hope u dont feel too dizzy',
    'also ist this quite big inside space',
    'for such a small building',
    'well nvm lets just destroy it',
    'and just move on'
]

message6 = [
    'that was a easy opponent',
    'well lets get to destroying this place',
    'there seems to be 3 reactors in here',
    'they all seem to be interconencted',
    'lets destroy each one in order',
    'when they are all destroyed ',
    'this place should selfdestruct',
    'ignoring the fact the celin will be filled',
    'with alotta holes',
    'well lets enter reactor1',
    '(go to reactor1 door and press G)'
]

message7 = [
    'that wasnt so bad ',
    'lets be quick and quickly destroy this place',
    'go out of this room imma barricade it ',
    'leavequick'

]


message8 = [
    'now enter reactor2 '
]

message9 = [
    'ok its getting difficult',
    'u should be able to handle the next one ',
    'now move out imma block this off aswell'
]

message10 = [
    'let me heal you up',
    'u should be able to destroy reactor3 now',
    'now go and destroy reactor3'
]

message11 = [
    'good work ',
    'now lets exit quickly '
]

message12 = [
    'damn we desroyed this place preety good',
    'now lets end ram altman',
    'keep marching right',
    'next part coming soon'
]


reactorStatus = 0
doorEnter = 1
doors = 'Bottom4'

doorDisabled1 = False
doorDisabled2 = True
doorDisabled3 = True
healthhasbeenset = False

rectX = 104
rectY = 380
rectH = 200
rectW = 150

reactorRect1 = pygame.Rect(rectX, rectY, rectW, rectH)
reactorRect2 = pygame.Rect(rectX + 304, rectY, rectW, rectH)
reactorRect3 = pygame.Rect(rectX + 528, rectY, rectW, rectH)

currentMessage = message1[messageIndex]

while Running:
    events = None
    for event in pygame.event.get():
       # print(event)
        if event.type == pygame.QUIT:
            Running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LCTRL and dialogue == True:
                messageIndex += 1
                if currentSection == 'Message1' and messageIndex > 3:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    portalAppear = True
                    currentSection = 'Message2'
                   # print(messageIndex)
                if currentSection == 'Message2' and messageIndex > 6:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message3'
                if currentSection == 'Message3' and messageIndex > 16:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message4'
                if currentSection == 'Message4' and messageIndex > 9:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Consent'
                if currentSection == 'Consent' and messageIndex > 1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Spell'
                if currentSection == 'Spell' and messageIndex > 3:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message5'
                if currentSection == 'Message5' and messageIndex > 4:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message6'
                if currentSection == 'Message6' and messageIndex > 10:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message7'
                if currentSection == 'Message7' and messageIndex > 3:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message8'
                if currentSection == 'Message8' and messageIndex > 0:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message9'
                if currentSection == 'Message9' and messageIndex > 2:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message10'
                if currentSection == 'Message10' and messageIndex > 2:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message11'
                if currentSection == 'Message11' and messageIndex > 1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message12'
                if currentSection == 'Message12' and messageIndex > 3:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    Running = False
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
               # if event.key == pygame.K_z:
                #    Weapons.assist(player)
                if event.key == pygame.K_g:
                    if guardAihasSpawned == True and guardAiSpawn == False:
                        if doorDisabled1 == False:
                            if player.playerRect.colliderect(reactorRect1):
                                backgroundState = 'Reactor1'
                                doorDisabled1 = True
                                player.x = 0
                                waves = True
                        if doorDisabled2 == False:
                            if player.playerRect.colliderect(reactorRect2):
                                backgroundState = 'Reactor2'
                                doorDisabled2 = True
                                player.x = 0
                                waves = True
                        if doorDisabled3 == False:
                            if player.playerRect.colliderect(reactorRect3):
                                backgroundState = 'Reactor3'
                                doorDisabled3 = True
                                player.x = 0
                                waves = True
    screen.fill((0, 0, 0)) 

    if currentSection == 'Message12' and backgroundState == 'Bottom3':
        if player.x < 0:
            backgroundState = 'FactoryDestroyed'
            player.x = 750

    if currentSection == 'Message8' and backgroundState == 'Reactor1':
        if player.x < 0:
            player.x = 750
            reactorStatus = 1
            if reactorStatus == 1:
                doors = 'Closed1'
                doorDisabled1 = True
            backgroundState = doors
            dialogue = True
        if player.x > 750:
            player.x = 750
    if currentSection != 'Message8' and backgroundState == 'Reactor1':
        if player.x < 0:
            player.x = 0
        if player.x > 750:
            player.x = 750

    if currentSection == 'Message10' and backgroundState == 'Reactor2':
        if player.x < 0:
            player.x = 750
            reactorStatus = 2
            if reactorStatus == 2:
                doors = 'Closed2'
                doorDisabled2 = True
            backgroundState = doors
            dialogue = True
        if player.x > 750:
            player.x = 750
    if currentSection != 'Message10' and backgroundState == 'Reactor2':
        if player.x < 0:
            player.x = 0   
        if player.x > 750:
            player.x = 750
    if currentSection == 'Message12' and backgroundState == 'Reactor3':
        if player.x < 0:
            player.x = 750
            reactorStatus = 3
            if reactorStatus == 3:
                doors = 'Closed3'
                doorDisabled3 = True
            backgroundState = doors
        if player.x > 750:
            player.x = 750
    if currentSection != 'Message12' and backgroundState == 'Reactor3':
        if player.x < 0:
            player.x = 0
        if player.x > 750:
            player.x = 750   


    if reactorStatus == 0:
        doors = 'Bottom4'
    if reactorStatus == 1:
        doors = 'Closed1'
        doorDisabled1 = True
    if reactorStatus == 2:
        doors = 'Closed2'
        doorDisabled2 = True
    if reactorStatus == 3:
        doors = 'Closed3'
        doorDisabled3 = True

    if doorEnter == 1:
        doorDisabled1 = False
        doorDisabled2 = True
        doorDisabled3 = True
    if doorEnter == 2:
        doorDisabled1 = True
        doorDisabled2 = False
        doorDisabled3 = True

    if doorEnter == 3:
        doorDisabled1 = True
        doorDisabled2 = True
        doorDisabled3 = False

    if dialogue == True and currentSection == 'Message1':
        currentMessage = message1[messageIndex]  
    if dialogue == True and currentSection == 'Message2':
        currentMessage = message2[messageIndex]
    if dialogue == True and currentSection == 'Message3':
        currentMessage = message3[messageIndex]
    if dialogue == True and currentSection == 'Message4':
        currentMessage = message4[messageIndex]
    if dialogue == True and currentSection == 'Spell':
        currentMessage = spell[messageIndex]
    if dialogue == True and currentSection == 'Message5':
        currentMessage = message5[messageIndex]
    if dialogue == True and currentSection == 'Consent':
        currentMessage = consentMsg[messageIndex]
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
    if dialogue == True and currentSection == "Message11":
        currentMessage = message11[messageIndex]
    if dialogue == True and currentSection == "Message12":
        currentMessage = message12[messageIndex]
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

    if waves == True:
        if allDead == True:
            if aiWaves < 10:
                AiSpawnAll = True
                aiWaves += 1
            else:
                waves = False
                aiWaves = 0
                dialogue = True


    backgroundDraw = bg.draw(screen, backgroundState)
    if currentSection == 'Spell' and dialogue == False:
        dialogue = True
    if currentSection == 'Message5' and hasTeleported == False:
        teleport = True
        hasTeleported = True
    if portalAppear == True:
        if player.playerRect.colliderect(portalRect):
            backgroundState = 'Mountain1'
            portalAppear = False
            dialogue = True
        
   # print(player.x, player.y)

    if backgroundState == 'Factory' and ramThiefHasSpawned == False:
        ramThiefHasSpawned = True
        ramThiefSpawn = True
        orc_List.append(RamThief)
        stab = True
        orbital = True
    if RamThief.health <= 0:
        ramThiefSpawn = False
       # orc_List.remove(RamThief)
    if currentSection == 'Consent' and player.y < 200:
        consent = True
    if consent == True and player.y >= 495 and currentSection == 'Consent':
        dialogue = True
    if currentSection == 'Message6' and dialogue == False and backgroundState == doors and guardAiSpawn == False and guardAihasSpawned == True:
        dialogue = True
    if backgroundState == 'Mountain1':
        if player.x < 22:
            player.x = 22
        if player.x > 750:
            player.x = 0
            backgroundState ='Bottom1'
    if backgroundState == 'Bottom1':
        if player.x < 0:
            player.x = 750
            backgroundState = 'Mountain1'
        if player.x > 750:
            player.x = 0
            backgroundState = 'Bottom2'
   # print(backgroundState)
    if backgroundState == 'Bottom2':
        if player.x < 0:
            player.x = 750
            backgroundState = 'Bottom1'
        if player.x > 750:
            player.x = 0
            backgroundState = 'Factory'
    if backgroundState == 'Factory':
        if currentSection == 'Message3' and ramThiefHasSpawned == False:
            dialogue = True
        if player.x < 0:
            player.x = 750
            backgroundState = 'Bottom2'
        if player.x > 750:
            player.x = 750
    if backgroundState == 'Bottom3':
        if player.x < 0 and currentSection == 'Message12' and backgroundState == 'Bottom3':
            player.x = 750
            backgroundState = 'FactoryDestroyed'
        if player.x < 0 and currentSection != 'Message12' and backgroundState == 'Bottom3':
            player.x = 0
        if player.x > 750:
            player.x = 0
            backgroundState = doors
    if backgroundState == doors:
        if player.x < 0:
            if guardAiSpawn == False:
                player.x = 750
                backgroundState = 'Bottom3'
            if guardAiSpawn == True:
                player.x = 0
        if player.x > 750:
            player.x = 750
   # print(currentSection)
    if backgroundState == 'Bottom3' and player.y > 495 and currentSection == 'Message5':
        dialogue = True

    if backgroundState == 'FactoryDestroyed' and dialogue == False:
        dialogue = True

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
        player.on_ground = False
        player.moving = False
        player.under = False

        Weapons.maceU = False
        Weapons.orbitalStarted = False
        Weapons.orbital = False
        Weapons.nuke = False
        Weapons.tntAnimD = False
        Weapons.stabActive = False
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
        orbital = False
        stab = False

        for i, ai in enumerate(allAi):
            ai.reset()
            aiSpawns[i] = False
        orc_List.clear()
        AiSpawnAll = False
        allDead = False
        waves = False
        aiWaves = 0
        newSpawn = True
        aiRestriction = False

        guardianAi.reset()
        guardAiSpawn = False
        guardAihasSpawned = False

        RamThief = RamAltman.ramAltman(650, 50, move, 65, 175)
        RamThief.healthChange(20)
        ramThiefSpawn = False
        ramThiefHasSpawned = False
        RamAttack = False
        AltmanAttack = False
        AltmanHasSpawned = False
        AltmanSpawn = False
        ram_Shower = ramShower.RamShower(800, 600, obj_amount=30, size=(50, 60))
        ramRain = False

        reactorStatus = 0
        doorEnter = 1
        doors = 'Bottom4'
        doorDisabled1 = False
        doorDisabled2 = True
        doorDisabled3 = True
        healthhasbeenset = False

        tp = phaseBreak.teleport(400, 250)
        teleport = False
        hasTeleported = False
        tpCounter = 0
        consent = False
        portalAppear = False

        messageIndex = 0
        currentSection = 'Message1'
        currentMessage = message1[0]
        backgroundState = 'Mountain10'
        dialogue = True
        movement = False
        bgChange = True
        Rain = False
        rainSound = True
        castleMusic = False

        Dead = False
        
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

    if currentSection == 'Message7':
        doorEnter = 1
    if currentSection == 'Message9':
        doorEnter = 2
    if currentSection == 'Message11':
        doorEnter = 3
        if healthhasbeenset == False:
            player.health = 3000
            healthhasbeenset = True

    player.playerUpdate()
    if movement == True:
        if orbital == True:
            if key[pygame.K_s] and Weapons.orbitalStarted != True:
                Weapons.rod()
            if key[pygame.K_q]:
                Weapons.stabShot(orc_List, player)
    
    if Weapons.orbitalStarted == True:
        bgChange = False
    if Weapons.orbitalStarted == False and ramThiefSpawn == False:
        bgChange = True
    if currentSection == 'Message4' and ramThiefSpawn == False and dialogue == False:
        dialogue = True
    if portalAppear == True:
        pygame.draw.rect(screen, (0, 255, 0), portalRect, 2)
    if ramThiefSpawn == True:
        RamThief.update()
        RamThief.draw(screen, gameFont)
    if guardAiSpawn == True:
        guardianAi.update()
        guardianAi.restriction(True)
        guardianAi.smartMove(player, True)
        guardianAi.attack(player, True)
        guardianAi.Draw(screen)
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

    if guardAihasSpawned == False and backgroundState == doors:
        guardAiSpawn = True
        guardAihasSpawned = True
        orc_List.append(guardianAi)
    if guardianAi.health <= 0 and guardAiSpawn == True:
        guardAiSpawn = False
    if teleport == True:
        dt = clock.tick(60) / 1000.0
        tp.update()
        tp.liftplayer(player)
        tp.animation(screen, dt)
        tp.fade_out(screen, dt)

    if tp.fading_out and teleport == True:
        backgroundState = 'Bottom3'

    if tp.animation_done and teleport == True:
        tpCounter += 1
       # print(tpCounter)

    if tpCounter >= 150:
        tpCounter = 0 
        teleport = False

    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)

   # if backgroundState == doors:
    #    pygame.draw.rect(screen, (0, 255, 0), reactorRect1, 2)
     #   pygame.draw.rect(screen, (0, 255, 0), reactorRect2, 2)
      #  pygame.draw.rect(screen, (0, 255, 0), reactorRect3, 2)
    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))

    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)

# import altmanFinale    (pretend this is not here)