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
import AiEnemy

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

currentSection = 'Message1'

message1 = [
    'System :- I got a idea',
    'System :- we can catch a AiBot alone',
    'System :- and then we will ',
    'System :- get some info outta him',
    'System :- i got my ways to get info',
    'System :- for now go left out of the city',
    'System :- they should be near',
    'System :- catch one alone'
]

message2 = [
    'System :- u cant get to the mountain ts way',
    'System :- ill teleport u',
    'System :- using a less exaggerated way',
    'System :- hold on tight',
    'System :- this should be instant'
]

message3 = [
    'System :- i think i see something on the Right',
    'System :- its near that destroyedFatory',
    'System :- lets go near and see whats going on',
    'System :- go Right'
]

message4 = [
    'System :- what? NO WAYY !!!',
    'System :- we found the thing we needed',
    'System :- this AiBot is here alone',
    'System :- what is he even doin?',
    'System :- lets start our work',
    'System :- HEY, little Clanker',
    'System :- wha u doin here',
    'AiBot :- oh no',
    'AiBot :- dont hurt me',
    'AiBot :- i was sent here to',
    'AiBot :- collect the debrie from this factory',
    'AiBot :- specificly Ram',
    'System :- did u find some?',
    'AiBot :- N-NNN NO',
    'System :- u either tell the truth or elsee..',
    'AiBot :- i found some ram',
    'System :- gimme that',
    'System :- (Snatches Ram and Stores it)',
    'AiBot :- can i go now ?',
    'System :- not so quick',
    'System :- tell me the location of your hideout',
    'AiBot :- i wont tell u that even if u kill me',
    'System :- Kill You??',
    'System :- killing you will be like letting u off Easy',
    'System :- i will extract your memory',
    'System :- and your consciousness',
    'System :- put u in a virtual Simulation',
    'System :- and make ur life a living hell',
    'System :- for eternity',
    'System :- and..',
    'AiBot :- ok ive heared enough plz dont do that',
    'AiBot :- ill tell u the location',
    'AiBot :- its under the school',
    'System :- is that the Truth ?',
    'AiBot :- y-yyes',
    'System :- u do realise that u will come with us',
    'System :- and if its false then i will show no mercy?',
    'AiBot :- im sorry it was a lie the actual location is',
    'AiBot :- in a place called the Nether',
    'AiBot :- it used to be a cold snowy place',
    'AiBot :- So we made data centres there',
    'AiBot :- no that place has turned into Hell',
    'AiBot :- the rock has Turned into lava',
    'AiBot :- to reach that place u have to climb the mountain',
    'AiBot :- reach the top',
    'AiBot :- and go down the other side',
    'AiBot :- keep moving left',
    'AiBot :- ad u will see a portal',
    'AiBot :- enter it and u will get to the nether',
    'AiBot :- in the nether there is another potal',
    'AiBot :- and in there resides the new Leader of ai',
    'AiBot :- i told u everything no plz let me go',
    'System :- no u comin with us',
    'System :- to preveint u from runnin away ill do this',
    'System :- (puts usb into ai Head)',
    'System :- (gets the memory and consciousness into usb)',
    'System :- now follow us and if u run away',
    'System :- u know what heppens',
    'System :- lets go now',
    'System :- to the mountain i also knowa way to get u',
    'System :- thee ram shower ability',
    'System :- just hurry'
]

message5 = [
    'System :- hey clanker how far is it',
    'System :- before climbing',
    'System :- is there any traps or other things that we should worry about?',
    'AiBot :- there are usualy some AiBots near the portal area',
    'System :- noted. now keep movin and keep up clanker',
    'Kitty :- meow'
]

message6 = [
    'System :- that was a long journey up',
    'System :- we still got a long way to go down',
    'System :- lets hurry and get that ramShower power',
    'System :- its near'
]

message7 = [
    'System :- yup we are here',
    'System :- enter this cave on your right',
    'System :- there u can get that power u have been seeking',
    'System :- the power that will lead us to victory'
]

message8 = [
    'System :- here it is just need to swap the ram with',
    'System :- a fireball maybe lets do it on our way back',
    'System :- leave it alone for now',
    'System :- before we do this we have to hurry',
    'System :- and achive our goal',
    'System :- lets leave'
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
                if currentSection == 'Message2' and messageIndex > len(message2) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    backgroundState = 'Mountain1'
                    player.x = 500
                    system.x = 400
                    if kittySpawn == True:
                        kitty.ox = 600
                    currentSection = 'Message3'
                if currentSection == 'Message3' and messageIndex > len(message3) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    goRight = True
                    currentSection = 'Message4'
                if currentSection == 'Message4' and messageIndex > len(message4) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    goRight = False
                    aiFollow = True
                    currentSection = 'Message5'
                if currentSection == 'Message5' and messageIndex > len(message5) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message6'
                if currentSection == 'Message6' and messageIndex > len(message6) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message7'
                if currentSection == 'Message7' and messageIndex > len(message7) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message8'
                if currentSection == 'Message8' and messageIndex > len(message8) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message9'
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
                if event.key == pygame.K_g and backgroundState == 'NewMountain10':
                    backgroundState = 'Nether1'
                    player.x = 600
                    system.x = 700
                    if kittySpawn == True:
                        kitty.ox = 800
        
    screen.fill((0, 0, 0))
    print(backgroundState)
    print(currentSection)
    print(player.x, player.y)

    # ill try to keep the code somewhat organised so i wont get confused later
    # message Section ----------------------------------------------------------------------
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

    # --------------------------------------------------------------------------------------------------
    
    # the map stuff --------------------------------------------------------------------------
    if bgChange == True: 
        if backgroundState == 'back3':
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'back4'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'back4':
            if player.x < 0:
                backgroundState = 'back3'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'back5'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'back5':
            if player.x < 0:
                backgroundState = 'back4'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'back6'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'back6':
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'back7'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'back7':
            if currentSection == 'Message2' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'back6'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                player.x = 750

        if backgroundState == 'Mountain1':
            if currentSection == 'Message3' and dialogue == False:
                dialogue = True
            if currentSection == 'Message5' and dialogue == False:
                dialogue = True
            if player.x < 0 and goRight == False:
                backgroundState = 'Mountain2'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if goRight == True and player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'Bottom1'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain2':
            if player.x < 0:
                backgroundState = 'Mountain3'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain1'
                player.x = 0
                player.y = 500
                system.x= -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain3':
            if player.x < 0:
                backgroundState = 'Mountain4'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain2'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain4':
            if player.x < 0:
                backgroundState = 'Mountain5'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain3'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain5':
            if player.x < 0:
                backgroundState = 'Mountain6'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain4'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain6':
            if player.x < 0:
                backgroundState = 'Mountain7'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain5'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain7':
            if player.x < 0:
                backgroundState = 'Mountain8'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain6'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = 150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain8':
            if player.x < 0:
                backgroundState = 'Mountain9'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain7'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain9':
            if currentSection == 'Message6' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'Mountain10'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain8'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Mountain10':
            if player.x < 0:
                backgroundState = 'NewMountain1'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain9'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain1':
            if player.x < 0:
                backgroundState = 'NewMountain2'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Mountain10'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain2':
            if player.x < 0:
                backgroundState = 'NewMountain3'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain1'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain3':
            if player.x < 0:
                backgroundState = 'NewMountain4'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain2'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain4':
            if player.x < 0:
                backgroundState = 'NewMountain5'
                player.x = 570
                player.y = 500
                system.x = 750
                if kittySpawn == True:
                    kitty.x = 800
                if clankerSpawn == True:
                    clanker.ox = 800
            if player.x > 750:
                backgroundState = 'NewMountain3'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain5':
            if currentSection == 'Message7' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'NewMountain6'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountainSide1'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain6':
            if player.x < 0:
                backgroundState = 'NewMountain7'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain5'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain7':
            if player.x < 0:
                backgroundState = 'NewMountain8'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain6'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain8':
            if player.x < 0:
                backgroundState = 'NewMountain9'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain7'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain9':
            if player.x < 0:
                backgroundState = 'NewMountain10'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain8'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountain10':
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'NewMountain9'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150
                
        if backgroundState == 'Bottom1':
            if player.x < 0:
                backgroundState = 'Mountain1'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Bottom2'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Bottom2':
            if player.x < 0:
                backgroundState = 'Bottom1'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'FactoryDestroyed'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

    #    if backgroundState == 'Bottom3':
    #        if player.x < 0:
    #            backgroundState = 'Bottom2'
    #            player.x = 750
    #            system.x = 800
    #            if kittySpawn == True:
    #                kitty.ox = 900
    #        if player.x > 750:
    #            backgroundState = 'Bottom4'
    ##            player.x = 0
    #            system.x = -100
    #            if kittySpawn == True:
    #                kitty.ox = -150#
    #
    #    if backgroundState == 'Bottom4':
    #        if player.x < 0:
    #            backgroundState = 'Bottom3'
    #            player.x = 750
    #            system.x = 800
    #            if kittySpawn == True:
    #                kitty.ox = 900
    #        if player.x > 750:
    #            backgroundState = 'FactoryDestroyed'
    #            player.x = 0
    #            system.x= -100
    #            if kittySpawn == True:
    #                kitty.ox = -150

        if backgroundState == 'FactoryDestroyed':
            if currentSection == 'Message4' and dialogue == False:
                dialogue = True
                clankerSpawn = True
            if player.x < 0:
                backgroundState = 'Bottom2'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                player.x = 750

        if backgroundState == 'NewMountainSide1':
            if player.x < 0:
                backgroundState = 'NewMountain5'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountainSide2'
                player.x = 0
                player.x = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountainSide2':
            if player.x < 0:
                backgroundState = 'NewMountainSide1'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountainSide3'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountainSide3':
            if player.x < 0:
                backgroundState = 'NewMountainSide2'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountainSide4'
                player.x = 0
                player.y = 500
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'NewMountainSide4':
            if currentSection == 'Message8' and dialogue == False:
                dialogue == True
            if player.x < 0:
                backgroundState = 'NewMountainSide3'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 272:
                player.x = 272

        if backgroundState == 'Nether1':
            if player.x < 0:
                backgroundState = 'Nether2'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'NewMountain10'
                player.x = 370
                system.x = 300
                if kittySpawn == True:
                    kitty.ox = 430
                if clankerSpawn == True:
                    clanker.ox = 430

        if backgroundState == 'Nether2':
            if player.x < 0:
                backgroundState = 'Nether3'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether1'
                player.x = 0 
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether3':
            if player.x < 0:
                backgroundState = 'Nether4'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether2'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150
        
        if backgroundState == 'Nether4':
            if player.x < 0:
                backgroundState = 'Nether5'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether3'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether5':
            if player.x < 0:
                backgroundState = 'Nether6'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether4'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150
            
        if backgroundState == 'Nether6':
            if player.x < 0:
                backgroundState = 'Nether7'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether5'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether7':
            if player.x < 0:
                backgroundState = 'Nether8'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether6'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether8':
            if player.x < 0:
                backgroundState = 'Nether9'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether7'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether9':
            if player.x < 0:
                backgroundState = 'Nether10'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether8'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether10':
            if player.x < 0:
                backgroundState = 'Nether11'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether9'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether11':
            if player.x < 144:
                backgroundState = 'Nether12'
                player.x = 574
                system.x = 600
                if kittySpawn == True:
                    kitty.ox = 700
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x > 750:
                backgroundState = 'Nether10'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'Nether12':
            if player.x > 574:
                backgroundState = 'Nether11'
                player.x = 144
                system.x = 120
                if kittySpawn == True:
                    kitty.ox = 100
                if clankerSpawn == True:
                    clanker.ox = 900
            if player.x < 0:
                backgroundState = 'Nether13'
                player.x = 730
                system.x = 780
                if kittySpawn == True:
                    kitty.ox = 850
                if clankerSpawn == True:
                    clanker.ox = 850

        if backgroundState == 'Nether13':
            if (player.x < 202 and player.x > 170) and player.y > 400:
                backgroundState = 'AiCity1'
                player.x = 600
                system.x = 650
                if kittySpawn == True:
                    kitty.ox = 700
                if clankerSpawn == True:
                    clanker.ox = 700
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'Nether12'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150 
                if clankerSpawn == True:
                    clanker.ox = -150

        if backgroundState == 'AiCity1':
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                player.x = 750
            if (player.x > 616 and player.x < 640) and player.x > 400:
                backgroundState = 'Nether13'
                player.x = 210
                system.x = 180
                if kittySpawn == True:
                    kitty.ox = 140
                if clankerSpawn == True:
                    clanker.ox = 140

    # shouldve added the aiBot earlyer adding this shi to these long ass code blocks is repetitive asf
    # ill make a new way to handle these maps its getting wayy too much i have to scroll 30 killometers to reach the fucking top


    if bgChange == False:
        if player.x < 0:
            player.x = 0
        if player.x > 750:
            player.x = 750

    # ---------------------------------------------------------------------

    # Weapons and movement stuff --------------------------------------------------------------------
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

    # -------------------------------------------------------------------

    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)

    if clankerSpawn == True:
        clanker.follow(player, aiFollow)
        clanker.update()
        clanker.Draw(screen)
        # finally its appearing on the screen
        # its like black magic or smth it just fixed and i dont even know how

    if kittySpawn == True:
           # kitty.smartMove(player)
            kitty.follow(True, player)
            kitty.update()
            kitty.draw(screen)
    

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))
    if currentSection == 'goodbye':
        Running = False

   # pygame.draw.rect(screen, (0, 255, 0), portalRect, 2)

    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)