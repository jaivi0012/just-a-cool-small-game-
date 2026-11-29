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

message1 = [
    'The Data centre has been destroyed',
    'and it has disappeared',
    'a portal has appeared in its place',
    'ENTER THE PORTAL'
]

message2 = [
    'That portl led u bac down the mountain',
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
    if dialogue == True and currentSection == 'Message4':
        currentMessage = message4[messageIndex]
    if dialogue == True and currentSection == 'Spell':
        currentMessage = spell[messageIndex]
    if dialogue == True and currentSection == 'Message5':
        currentMessage = message5[messageIndex]
    if dialogue == True and currentSection == 'Consent':
        currentMessage = consentMsg[messageIndex]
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
    if currentSection == 'Spell' and dialogue == False:
        dialogue = True
    if currentSection == 'Message5' and hasTeleported == False:
        teleport = True
        hasTeleported = True
    if portalAppear == True:
        if player.playerRect.colliderect(portalRect):
            player.x == 550
            backgroundState = 'Mountain1'
            portalAppear = False
            dialogue = True
        
    print(player.x, player.y)

    if backgroundState == 'Factory' and ramThiefHasSpawned == False:
        ramThiefHasSpawned = True
        ramThiefSpawn = True
        orc_List.append(RamThief)
        stab = True
    if RamThief.health <= 0:
        ramThiefSpawn = False
    if currentSection == 'Consent' and player.y < 200:
        consent = True
    if consent == True and player.y >= 495 and currentSection == 'Consent':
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
    print(backgroundState)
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
        if player.x < 0:
            player.x = 0
        #    player.x = 750
        #    backgroundState = 'Factory'
        if player.x > 750:
            player.x = 0
            backgroundState = 'Bottom4'
    if backgroundState == 'Bottom4':
        if player.x < 0:
            player.x = 750
            backgroundState = 'Bottom3'
        if player.x > 750:
            player.x = 750

    if backgroundState == 'Bottom3' and player.y > 495 and currentSection == 'Message5':
        dialogue = True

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
        print(tpCounter)

    if tpCounter >= 150:
        tpCounter = 0 
        teleport = False

    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)
    

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))

    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)