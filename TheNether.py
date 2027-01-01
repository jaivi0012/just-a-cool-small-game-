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
Timmy = TimmyTheTeen.Timmy(200, 375, 1200000000) # health increse for timmmy as i was able to beat him in my testig i dont want that so heakth increse 

playMusic = False
itsStillGoinOn = False
musicHasBeenPlayed = False #changed
# for the past few mins i have been wondering why music inst playig now i kow why musicHasBeenPlayed is True its supposed to be False ill change it now 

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
    'System :- is there any traps or other things that ', 
    'System :- we should worry about?',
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

message9 = [
    'System :- what is this?',
    'AiBot :- this is the nether dimention trying to escape',
    'AiBot :- into this world',
    'System :- so its that bad in there huh?',
    'System :- player Keep Moving',
    'System :- i have given both u and cat fire resistance',
    'System :- We Will Not Stop',
    'Kitty :- Meow'
]

message10 = [
    'System :- before we enter this portal',
    'System :- care to tell the name of ur leader?',
    'AiBot :- i really cant remember correctly',
    'AiBot :- that Memorysector is kinda curropted',
    'AiBot :- let me try to recover it',
    'AiBot :- its smth like To--mmy no no',
    'AiBot :- Ta--mmy no no',
    'AiBot :- Timmy?',
    'AiBOt :- yea its Timmy his name is Timmy',
    'System :- what the Actual F*ck is going on',
    'System :- how The Fu*k is He Here',
    'System :- i swear to god',
    'System :- every fuc*ing day i have to deal w s*it like this',
    'System :- player is cooked like',
    'System :- even i might struggle to save him',
    'System :- Timmy is a entity that is very powerful',
    'System :- almost as powerful as me',
    'System :- u gonna need all the protection u can get',
    'System :- imma increse ur health to 10,000',
    'System :- and give u armour with 10,000 durability',
    'System :- if anything goes wrong run like anywhere.',
    'System :- any Other place will be',
    'System :- safer than staying near timmy ',
    'System :- he has insane agility damage and',
    'System :- he is smart asf',
    'System :- he is known as the MasterBaiter',
    'System :- he baits and then attacks when u make a mistake',
    'System :- your wolves also dont work inside the nether so',
    'System :- good luck may god be with u now enter the portal',
    'Developr :- go to porta and press G',
    'Develiper :- if that doesnt work then jump and press G in air'
]

message11 = [
    'System :- so this is the nether',
    'System :- a very warm place i would say',
    'System :- Kitty is prolly lovin this plac',
    'Kitty :- mrpp moew meow',
    'AiBot :- what is heppening to me',
    'AiBot :- aaaaaa',
    'AiBot :- Timmy forive me as i have betrayed u',
    'AiBot :- please donttttttt',
    '(AiBot dies)',
    'System :- what was that',
    'System :- he just died',
    'System :- he really is powerful ',
    'System :- player we should hurry',
    'System :- try to buy as much time as possible',
    'System :- i wont let u die so dont worry',
    'System :- now move Forward to the Left'
]

message12 = [
    'System :- here they are the aiBots',
    'System :- that were goin out to attack orc City',
    'System :- get to work and kill em all',
    'System :- go on dont leave a single one alive',
    'System :- show no mercy',
    'System :- after defeating them keep moving forward',
    'System :- kill any more if u see them along the way'
]

message13 = [
    'System :- more of em here',
    'System :- kill em aswell and keep movin forward'
]

message14 = [
    'System :- so much are here',
    'System :- kill em aswell'
]

message15 = [
    'System :- what the?',
    'System :- sice when does it rain in a place this hellish',
    'System :- i feel like great danger is near',
    'System :- player stay on high alert'
]

message16 = [
    'System :- damn such a big castle',
    'System :- they must be doin good',
    'System :- well they do have the biggest army in the world',
    'System :- but damn nice castle',
    'System :- we shoudve taken care of the army first',
    'System :- this army of hundreds of thousands',
    'System :- couldve helped us but',
    'System :- we went for the ram first and someone else',
    'System :- took the chance to take the army',
    'System :- but atleast by going for ram First we got u kitty',
    'Kitty :- purr meow',
    'System :- aww such a good kitty u deserver millions of pets',
    'Kitty :- meow moew purr meow'
]

message17 = [
    'System :- i take it back',
    'System :- every positive thing i have said',
    'System :- i take it all back',
    'System :- these aiBots are not doin good ',
    'System :- neither is their leaderdoin any good',
    'System :- they poor asf its almost laughable',
    'System :- i feel a presence',
    'System :- there he is TimmyTheTeen',
    'System :- u look thin',
    'System, :- got enough buget for ur food ? ',
    'System :- hahahaha',
    'Timmy :- dont make a fool of yourself',
    'Timmy :- this was all a trap to lure u in',
    'Timmy :- by his time the path u came from is',
    'Timmy :- covered with over 100K AiBots',
    'Timmy :- and the path forward is',
    'Timmy :- out of bounds for ppl like u',
    'Timmy :- and ill make Sure of it',
    'TimmyThought (that cant be the evilcat can it?)',
    'TimmyThought (a being as powerful as evilCat would)',
    'TimmyThought (never follow such lowlives)',
    'TimmyThought (it must be a normal Cat)',
    'Timmy :- be sure to keep ur weak little cat away',
    'Timmy :- i wouldnt want a poor cat to get hurt',
    'Timmy :- because two fools decided to pull it into battle',
    'System :- if i were u i wouldnt let my guard down',
    'System :- its a 2v1 after all',
    'System :- and the cat is fine not like a weakling like u',
    'System :- could even harm the cat and if u try then ill step in',
    'System :- and from our past battles u know i can beat u',
    'System :- so lets not do this',
    'Timmy :- u cant fight me in that floating orb form',
    'System :- well i wont but player will',
    'Timmy :- lets see then who is more powerful then',
    'System :- fine then let the batte begin'

]

message18 = [
    'System :- player u cant defeat this guy ',
    'System :- he is lowk cooking u',
    'System :- id say ur best bet is to run past him',
    'System :- into that egg shaped pod',
    'System :- that is a portal and we can run to AiCity',
    'System :- we have bought enought time we will run to city',
    'System :- hide in there and figure out his weekness',
    'Timmy :- plannin to run away now Huh?',
    'Timmy :- uk what ill let u run away',
    'Timmy :- leave quick and run into the AiCity ',
    'Timmy :- just remember if u run away then mostof aiBots',
    'Timmy :- will be hunting you',
    'System :- its better to be alive and hide than to',
    'System :- fight and die i see great potential in you',
    'System :- ill heal u up and then we will run ',
    'System :- make sure to run left',
    'Developer :- run Left runnin right may break the game',
    'Developer :- timmy notmovin is expected i will fix it later',
    'Developer :- just move Left'
]

message19 = [
    'System :- thisplace is kinda nice tbh',
    'System :- but we dont have time to admire',
    'System :- quick run as far as u can',
    'Next part comin soon'
]

# first my laptop died and refused to boot and now my hackatime is having issues fk my bad luck

# its 4:10 in the morning i got 6 hr and 17 mins and a total od 21 hrs before this night this was mygoal
# now considering i have drunk enough coffee to stay awake for the next month i dont think this is the time to stop
# i got til 10:00 in the morning to get as much hours as i can after that hours stop counting ill work to get 25 total hours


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
                    goIntoTheSide = True
                    currentSection = 'Message8'

                if currentSection == 'Message8' and messageIndex > len(message8) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message9'

                if currentSection == 'Message9' and messageIndex > len(message9) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message10'

                if currentSection == 'Message10' and messageIndex > len(message10) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    player.health = 10000
                    duraShowAndUse = True
                    currentSection = 'Message11'

                if currentSection == 'Message11' and messageIndex > len(message11) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    clankerSpawn = False
                    currentSection = 'Message12'

                if currentSection == 'Message12' and messageIndex > len(message12) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    waveAmount = 20
                    waves = True
                    itsStillGoinOn = True
                    playMusic = True
                    currentSection = 'Message13'

                    #finally the music is working i have been tryna get it to work for so long 

                if currentSection == 'Message13' and messageIndex > len(message13) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    waves = True
                    currentSection = 'Message14'

                if currentSection == 'Message14' and messageIndex > len(message14) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    waves = True
                    currentSection = 'Message15'

                if currentSection == 'Message15' and messageIndex > len(message15) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    raining = True
                   # rainSoundOn = True
                    currentSection = 'Message16'

                if currentSection == 'Message16' and messageIndex > len(message16) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message17'

                if currentSection == 'Message17' and messageIndex > len(message17) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    timmyMove = True
                   # bgChange = False
                    iWannaDecide = True
                    player.health = 10000
                    pygame.mixer.music.load('Sounds/OblivionFire.mp3') 
                    pygame.mixer.music.set_volume(0.8)       
                    pygame.mixer.music.play(-1) 
                    armourDurability = 10000
                    timmyMove = True
                    currentSection = 'Message18'

                if currentSection == 'Message18' and messageIndex > len(message18) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    player.health = 10000
                    armourDurability = 10000
                    currentSection = 'Message19'

            if currentSection == 'Message19' and messageIndex > len(message19) -1:
                messageIndex = 0
                dialogue = False
                movement = True
                currentSection = 'End'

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
                if event.key == pygame.K_g and backgroundState == 'NewMountain10':
                    backgroundState = 'Nether1'
                    player.x = 600
                    player.y = 500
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
    if dialogue == True and currentSection == 'Message15':
        currentMessage = message15[messageIndex]
    if dialogue == True and currentSection == 'Message16':
        currentMessage = message16[messageIndex]
    if dialogue == True and currentSection == 'Message17':
        currentMessage = message17[messageIndex]
        if currentMessage == 'System :- there he is TimmyTheTeen':
            timmySpawn = True
    if dialogue == True and currentSection == 'Message18':
        currentMessage = message18[messageIndex]
    if dialogue == True and currentSection == 'Message19':
        currentMessage = message19[messageIndex]

    # its 6:03 in the morning i can hear colors and see sound its actually a wave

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
                    kitty.ox = -150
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
                    kitty.ox = 800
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
            if player.x < 0 and goIntoTheSide == False:
                backgroundState = 'NewMountain6'
                player.x = 750
                player.y = 500
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if clankerSpawn == True:
                    clanker.ox = 900
            elif goIntoTheSide == True and player.x < 0:
                player.x = 0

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
            if currentSection == 'Message9' and dialogue == False:
                dialogue = True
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
            if currentSection == 'Message10' and dialogue == False:
                dialogue = True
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
                player.y = 500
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
                dialogue = True
                goIntoTheSide = False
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
            if currentSection == 'Message11' and dialogue == False:
                dialogue = True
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
            if currentSection == 'Message12'and dialogue == False:
                dialogue = True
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
            if currentSection == 'Message13' and dialogue == False:
                dialogue = True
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
            if currentSection == 'Message14' and dialogue == False:
                dialogue = True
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
            if itsStillGoinOn == True:
                pygame.mixer.music.fadeout(2000)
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
            if currentSection == 'Message15' and dialogue == False:
                dialogue = True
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
            if currentSection == 'Message16' and dialogue == False:
                dialogue = True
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
            if currentSection == 'Message17' and dialogue == False:
                dialogue = True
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

                # its still got bugs but after a entire night of looking at this i cant ill do the rest of the time in lapse making assets

        if backgroundState == 'AiCity1':
            if currentSection == 'Message19' and dialogue == False:
                dialogue = True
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

    if currentSection == 'Message18' and dialogue == True:
        timmyMove = False

    if backgroundState != 'Nether12':
        timmySpawn = False
    
    key = pygame.key.get_pressed()
    text = gameFont.render(f"Health: {player.health}", True, (255, 255, 255))

    backgroundDraw = bg.draw(screen, backgroundState)

    if movement == True:
        player.move(key, backgroundState)
        player.playerDirection(key)

    if player.health <= 0:
        Dead = True

    if Dead == True:
        screen.blit(gameFont.render('YOU DIED', True, (255, 0, 0)), (340, 280))
        pygame.display.flip()
        pygame.time.delay(1000)
        pygame.event.clear()
        pygame.mixer.music.stop()
        pygame.mixer.stop()

        player.x, player.y, player.y_velocity = 0, 500, 0
        player.health, player.Direction, player.jumpCounter = 3000, 'Right', 0
        player.on_ground = player.moving = player.under = False

        Weapons = weapons.Weapons(player)
        system = friendlySystem.System(400, 600, player)
        kitty = evilCat.evilCat(600, 475, 100000, 2.5, True)
        clanker = AiEnemy.AiEnemy(450, 460, 140, 200, 99999999, 3.5)
        Timmy = TimmyTheTeen.Timmy(200, 375, 120000)

        for i, ai in enumerate(allAi):
            ai.reset()
            aiSpawns[i] = False
        orc_List.clear()

        stabby = attack = waves = endlessWaves = AiSpawnAll = False
        lunge = downwardLunge = orbital = stab = allDead = True
        stabbyCounter = lungeCounter = maceCounter = aiWaves = healthDiff = 0
        waveAmount = 10
        armourDurability = 10000
        duraShowAndUse = False

        timmySpawn = timmyHasBeenSpawned = timmyIsOnTheList = timmyMove = False
        raining = rainSoundOn = rainBegin = False
        playMusic = itsStillGoinOn = musicHasBeenPlayed = False
        clankerSpawn = aiFollow = goRight = goIntoTheSide = False
        iWannaDecide = change = castleMusic = False
        kittySpawn = bgChange = True

        backgroundState = 'back3'
        currentSection = 'Message1'
        messageIndex = 0
        currentMessage = message1[0]
        dialogue = True
        movement = False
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
    if playMusic == True and musicHasBeenPlayed == False:
        # i swear to god my mind is like turning off automatically how tf am i missing such obvius logic bugs
        # its 3:07 in the morning i got 5Hr and 28 mins done my goal is 10 hr before 10 in the morning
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
        # idk why tf i used two variables in here but ig it is what it is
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

    if raining:
        rainFx.update(screen)
    if raining and not rainSoundOn:
        rain_sound.play(-1)
        rainSoundOn = True
    elif not raining and rainSoundOn:
        rain_sound.stop()
        rainSoundOn = False

    # alot of this code has alredybeen made by me so i just go out fetch the code that i have alredy made and i slap it on here

    if currentSection == 'End':
        Running = False

   # pygame.draw.rect(screen, (0, 255, 0), portalRect, 2)

    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)

import AiCity