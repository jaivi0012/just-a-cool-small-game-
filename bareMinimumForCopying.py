# asked ai to remove unessesay parts and make a bare minimum for copying 
# ai cant do a job for shi it kee[s  adding its own wierd features
# fine ill do it myself
# ill make the bare minimum for copying great again
# here comes the greatest bare minimum for copying 

import pygame
import sys, os

if hasattr(sys, '_MEIPASS'):
    os.chdir(sys._MEIPASS)
else:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import playerLogic
import weapons
import orcSpawn
import pumpkinBoss
import backgroundLoader
import orcBoss
import evilCat
import rain
import friendlySystem
import AiEnemy
import TimmyTheTeen

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(100000)
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
bg = backgroundLoader.background()
backgroundDraw = None
player = playerLogic.Player(0, 500)
system = friendlySystem.System(400, 600, player)
kitty = evilCat.evilCat(600, 475, 100000, 2.5, True)  
Weapons = weapons.Weapons(player)
clanker = AiEnemy.AiEnemy(450, 460, 140, 200, 99999999, 3.5)
clankerSpawn = False
kittySpawn = True
Running = True
stabby = False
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
bgChange = True
aiFollow = False
stabbyCounter = 0
movement = True
goRight = False
backgroundState = 'back3'
portalRect = pygame.Rect(328, 145, 155, 230)
gameFont = pygame.font.Font(None, 36)
messageIndex = 0

aiConfigs = [
    (50, 2.5),  (500, 2.7), (30, 2.2),  (300, 3.5), (400, 1.5),
    (100, 2.4), (507, 2.3), (150, 1.1), (600, 2.1), (700, 2.9),
    (750, 1.9), (244, 3.5), (124, 3.4), (470, 3.1), (290, 2.0),
    (550, 1.8), (215, 1.6), (703, 2.4), (740, 1.4), (660, 4.0),
]
allAi = []
aiSpawns = []
for x, speed in aiConfigs:
    allAi.append(AiEnemy.AiEnemy(x, 460, 140, 200, 400, speed))
    aiSpawns.append(False)

waves = False
endlessWaves = False
waveAmount = 10
aiWaves = 0
AiSpawnAll = False
allDead = True

rainFx = rain.RainSystem(800, 600)
rain_sound = pygame.mixer.Sound("Sounds/rain.ogg")
rain_sound.set_volume(0.8)
raining = False
rainSoundOn = False

armourDurability = 10000
healthDiff = 0
duraShowAndUse = False

goIntoTheSide = False
iWannaDecide = False
rainBegin = False

timmySpawn = False
timmyHasBeenSpawned = False
timmyIsOnTheList = False
timmyMove = False
Timmy = TimmyTheTeen.Timmy(200, 375, 1200000000)

playMusic = False
itsStillGoinOn = False
musicHasBeenPlayed = False

currentSection = 'Message1'

message1 = [
    ''
]

currentMessage = message1[messageIndex]
text = None
maceCounter = 0
dialogueBox = pygame.image.load('dialogueBox.png').convert_alpha()
castleMusic = False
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
                    dialogue = False
                    movement = True
                    currentSection = 'Message2'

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
               # if event.key == pygame.K_z:
               #     Weapons.assist(player)  no wolves this level
                if event.key == pygame.K_e and downwardLunge == True and player.y < 500:
                    Weapons.downwardLunge(player)
                    downwardLunge = False
                if event.key == pygame.K_p and kitty.petting == False:
                    if player.playerRect.colliderect(kitty.petRect):
                        kitty.pet()

    screen.fill((0, 0, 0))
    print(backgroundState)
    print(currentSection)
    print(player.x, player.y)

    if dialogue == True and currentSection == 'Message1':
        currentMessage = message1[messageIndex]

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

    system.follow(True)
    system.update()
    system.draw(screen)

    player.playerUpdate()
    if movement == True:
        if orbital == True:
            if key[pygame.K_s] and Weapons.orbitalStarted != True:
                Weapons.rod()
            if key[pygame.K_q]:
                Weapons.stabShot(orc_List, player)

    if playMusic == True and musicHasBeenPlayed == False:
        pygame.mixer.music.load('Sounds/playingWithFire.mp3') 
        pygame.mixer.music.set_volume(0.8)       
        pygame.mixer.music.play(-1) 
        musicHasBeenPlayed = True


    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)

    if waves and allDead:
        if aiWaves < waveAmount:
            AiSpawnAll = True
            aiWaves += 1
        else:
            waves = False
            aiWaves = 0

    if endlessWaves:
        for i in range(len(allAi)):
            if not aiSpawns[i]:
                allAi[i].reset()
                aiSpawns[i] = True

    if AiSpawnAll:
        for i in range(len(allAi)):
            aiSpawns[i] = True
        AiSpawnAll = False

    for i, ai in enumerate(allAi):
        if aiSpawns[i]:
            if ai.health <= 0:
                aiSpawns[i] = False
                ai.reset()
                if ai in orc_List:
                    orc_List.remove(ai)
            else:
                ai.approach(player, True)
                ai.attack(player, True)
                ai.attackDog(Weapons.wolves)
                ai.restriction(True)
                ai.update()
                ai.Draw(screen)
                if ai not in orc_List:
                    orc_List.append(ai)

    allDead = not any(aiSpawns)
    if iWannaDecide == False:
        bgChange = allDead and not waves and not endlessWaves  
    if iWannaDecide == True:
        bgChange = False
        

    if duraShowAndUse == True:
        dura_text = gameFont.render(f"Durability: {int(armourDurability)}", True, (160, 32, 240))
        screen.blit(dura_text, (20, 50))
        if armourDurability > 0:
            if player.health < 10000:
                healthDiff = 10000 - player.health
                if healthDiff <= armourDurability:
                    player.health += healthDiff
                    armourDurability -= healthDiff

                elif healthDiff > armourDurability:
                    player.health += armourDurability
                    armourDurability = 0

        if armourDurability <= 0:
            duraShowAndUse = False

    if timmySpawn == True:

        if timmyHasBeenSpawned == False or timmyIsOnTheList == False:
            orc_List.append(Timmy)
            timmyIsOnTheList = True
            timmyHasBeenSpawned = True

        if timmyMove == True:
            Timmy.keepTrackOfPlayer(player)
            Timmy.usingBrainToMoveCuzHeHasAFukinMace(player)
            Timmy.rushInAndAttack(player)
        Timmy.update()
        Timmy.draw(screen)

        timmy_text = gameFont.render(f"Timmy HP: {int(Timmy.health)}", True, (255, 255, 255))
        screen.blit(timmy_text, timmy_text.get_rect(topright=(780, 20)))

    if player.health < 1000 and currentSection == 'Message18':
        dialogue = True
        iWannaDecide = False

    if clankerSpawn == True:
        clanker.follow(player, aiFollow)
        clanker.update()
        clanker.Draw(screen)

    if kittySpawn == True:
           # kitty.smartMove(player)
            kitty.follow(True, player)
            kitty.update()
            kitty.draw(screen)
    

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))

    if raining:
        rainFx.update(screen)
    if raining and not rainSoundOn:
        rain_sound.play(-1)
        rainSoundOn = True
    elif not raining and rainSoundOn:
        rain_sound.stop()
        rainSoundOn = False

    if currentSection == 'End':
        Running = False

   # pygame.draw.rect(screen, (0, 255, 0), portalRect, 2)

    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)

# here it is te greatest bare minimum for copying