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
import friendlySystem
import TimmyTheTeen

# oh man just tested Timmy he doesnt stand a chance Timmy is about to get bullied by the player

# holy shit i made timmy too powerful

# i think timmy will bully the player now and he isnt even finished yet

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
Timmy = TimmyTheTeen.Timmy(500, 375, 999999999)
kittySpawn = True
TimmySpawn = True
Running = True
stabby = False
orc_List = [Timmy]
Dead = False
lunge = True
attack = False
lungeCounter = 0
change = False
dialogue = False
orbital = True
downwardLunge = True
stab = True
stabbyCounter = 0
movement = True
backgroundState = 'AiCityCave3'
gameFont = pygame.font.Font(None, 36)
currentSection = 'Castle1'
text = None
maceCounter = 0
dialogueBox = pygame.image.load('dialogueBox.png').convert_alpha()
castleMusic = False
while Running:
    events = None
    for event in pygame.event.get():
        print(event)
        if event.type == pygame.QUIT:
            Running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LCTRL and dialogue == True:
                messageIndex += 1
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
                if event.key == pygame.K_z:
                    Weapons.assist(player)
                if event.key == pygame.K_e and downwardLunge == True and player.y < 500:
                    Weapons.downwardLunge(player)
                    downwardLunge = False
                if event.key == pygame.K_p and kitty.petting == False:
                    if player.playerRect.colliderect(kitty.petRect):
                        kitty.pet()
                       # print('Pettingggg')

                if event.key == pygame.K_m:
                    backgroundState = input('enter a Valid Background name :- ')

               # print(event.key)
        
    screen.fill((0, 0, 0))

  #  print(event.key)

   # print(player.x, player.y)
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

   # print(backgroundState)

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

   # print(key)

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

    if TimmySpawn == True:
        Timmy.keepTrackOfPlayer(player)
        Timmy.usingBrainToMoveCuzHeHasAFukinMace(player)
        Timmy.rushInAndAttack(player)
        Timmy.update()
        Timmy.draw(screen)
        
    if kittySpawn == True:
           # kitty.smartMove(player)
            kitty.follow(True, player)
            kitty.update()
            kitty.draw(screen)
    

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
           # textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
           # screen.blit(textSurface, (80, 535))
    if currentSection == 'goodbye':
        Running = False
    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)