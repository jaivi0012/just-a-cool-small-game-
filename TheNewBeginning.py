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
import friendlySystem
import phaseBreak
import orcBoss
import AiEnemy

pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(100000)
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
bg = backgroundLoader.background()
tp = phaseBreak.teleport(400, 250)
backgroundDraw = None
hostility = False
player = playerLogic.Player(0, 500)   
Weapons = weapons.Weapons(player)
system = friendlySystem.System(400, 250, player)
orcBoss = orcBoss.orcBoss(450, 425, 6000, 150, 150)
kitty = evilCat.evilCat(600, 475, 100000, 2.5, hostility)
book = pygame.image.load('Book.png')
bookRect = pygame.Rect( 450, 525, 35, 35)
bookD = pygame.transform.scale(book, (35, 35))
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
for x, speed in aiConfigs:
    allAi.append(AiEnemy.AiEnemy(x, aiY, aiWidth, aiHeight, 400, speed))
    aiSpawns.append(False)

waves = False
endlessWaves = False
waveAmount = 10     
aiWaves = 0
AiSpawnAll = False
allDead = True
hideAi = False
aiHostility = True
orcBossFollowing = False
orcBossFight = False
bookDraw = True
teleport = False
hasTeleported = False
orcBossSpawn = False
canGoBack = False
cantGoDown = False
dontGoDown = False
kittySpawn = False
systemSpawn = False
isFollowing = False
systemhasappeared = False
following = False
Running = True
stabby = True
assistance = True
orc_List = []
Dead = False
lunge = True
attack = False
lungeCounter = 0
tpCounter = 0
thinkingCounter = 0
change = False
dialogue = True
orbital = True
downwardLunge = True
orcBossGoOut = False
stab = True
stabbyCounter = 0
movement = True
backgroundState = 'School5'
gameFont = pygame.font.Font(None, 36)
currentSection = 'Message1'
catFollowing = False
doorRect = pygame.Rect(138, 380, 100, 150)
gutterRect = pygame.Rect(0, 520, 80, 40)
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
    'System :- ok i have appeared',
    'System :- now go to that book',
    'System :- ill read it to u'
]

message4 = [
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
    'System :- get out of the school first',
    'System :- go Right'
]

message5 = [
    'System :- now that we are out of the school',
    'System :- lets go find that TOMB',
    'System :- THE TOMB with all the ram',
    'System :- according to the book',
    'System :- we have to travel right',
    'System :- it says that',
    'System :- if we see a old cherry blossum tree',
    'System :- that means we are on the right path'
]

message6 = [
    'System :- here is the old tree',
    'System :- we are on the correct path',
    'System :- keep movin'
]

message7 = [
    'System :- this is bad ',
    'System :- this lake looks impossible to swim across',
    'System :- how will we reach the other side',
    'System :- lets try to think of something '
]

message8 = [
    'System :- i figured it out',
    'System :- i will just telelport you to the other side',
    'System :- hold on tight imma initiate'
]

spell = [
    'SDEFEW CAT AFSG CASEOH ASDVS',
    'DFAS PASA ASDCX WOOF AEFSVSD',
    'FORBIDDEN TECHNIQUE',
    'PHASE BREAK'
]

message9 = [
    'System :- according to the book it shuld be near',
    'System :- hmm where could it be'
]

message10 = [
    'System :- that rock seems odd',
    'System :- maybe there is a entrance under it',
    'System :- according to th book its underground',
    'System :- imma just move it'
]

message11 = [
    'System :- look there it is the enterance',
    'System :- we finally found it',
    'System :- better go inside quickly'
]

message12 = [
    'System :- enter that door its probbly inside',
    '(PRESS G WHILE BEING ON THE DOOR TO ENTER)'
]

message13 = [
    'System :- look there it is all the ram',
    'System :- the ram shortage is over',
    'System :- i cant belive we found it ',
    'System :- these two giant crates have ram chips',
    'System :- millions of tiny ram chips',
    'System :- lets get it back to the city',
    'System :- wut we cant lift all that ',
    'System :- i got a idea',
    'System :- summon your friend orcKing',
    'System :- remember the ram u have?',
    'System :- the one u got after',
    'System :- defeating ramAltman for the first time',
    'System :- yea eat it now',
    'System :- summon him he can get all this ram back',
    'System :- press L to Eat ram and summon OrcKing'
]

message14 = [
    'orcBoss :- thanks for helping me',
    'orcBoss :- and where are w...',
    'orcBoss :- what is all this',
    'orcBoss :- is this the ram that was stolen ?',
    'orcBoss :- u worked really hard to get this',
    'orcBoss :- but this isnt nearly as much',
    'orcBoss :- the amount stolen was way more than this',
    'orcBoss :- but it will last us some time',
    'orcBoss :- enouh time for us to make more',
    'orcBoss :- u have done a good job little one',
    'orcBoss :- u will be rewarded for this',
    'orcBoss :- for now ill work on getting this back',
    'orcBoss :- u can go to the surface for now',
    'orcBoss :- ill make u a portal to my castle',
    'orcBoss :- just wait up there for some mins'
]

message15 = [
    'System :- you cant get back up there can u?',
    'System :- i wonder what u will do ',
    'System :- wait',
    'System :- i think i see someone coming down',
    'System :- looks like a cat',
    'System :- i think i recognise this cat',
    'System :- yea i recognise this cat for sure',
    'System :- its the one and only EvilCat',
    'System :- this cat is verystrong',
    'System :- fight with this cat is not Recommended',
    'System :- we should try to resolve this peacefully',
    'System :- trust me you dont wanna fight this cat',
    'System :- we need to try and negotiate',
    'System :- try to avoid fight at all cost'
]

message16 = [
    'evilCat :- MEow',
    'System :- hi why have u come to a place like this',
    'evilCat :- purr mrrp meow',
    'evilCat :- meoow meoow mrrp meow',
    'System :- this cat is verypowrful',
    'System :- even i cant understand him',
    'System :- he myst be asking for something',
    'System :- what can we do? what does it need?',
    'Objective :- go near cat press P to Pet'
]

message17 = [
    'evilCat :- purr purr (HAppy cAt)',
    'System :- ...',
    'System :- u just petted the cat',
    'System :- well its a cat ofc it wants pets',
    'System :- but u petted the evil cat and ur still alive',
    'System :- or maybe im stupid and its a normal cat',
    'System :- the poor cat just wanted to get pets',
    'System :- lets take it along with us ',
    'System :- it will just suffer in this world if left alone',
    'System :- kitty come with us',
    'Kitty :- meow'
]

message18 = [
    'orcBoss :- what ar u guys doin here',
    'orcBoss :- arent u supposed to be at the surface?',
    'orcBoss :- wait thatt...',
    'orcBoss :- IS THAT THE EVILCAT????',
    'orcBoss :- what is that cat doing here',
    'orcBoss :- ive heared stories',
    'orcBoss :- they say the cat holds enormous power',
    'orcBoss :- the cat is so powerul no one can understnd it',
    'Kitty :- meow',
    'orcBoss :- THE CAT SPOKE ITS THE LEGENDARY CAT',
    'orcBoss :- QUICLY RUN OUT SAVE UR LIVES',
    'orcBoss :- AAAAA',
    'System :- that guy is clearly high on something',
    'System :- its clearly just a noral cat',
    'orcBoss :- is it really a normal cat?',
    'System :- yea it is',
    'System :- he even petted that cat',
    'orcBoss :- if u petted it and it didnt hurt u',
    'orcBoss :- then it must be a normal cat',
    'orcBoss :- i was stressin over nothin',
    'orcBoss :- now lets get out',
    'orcBoss :- there is no ladder here',
    'orcBoss :- doesnt matter i can just teleport u up'
]

message19 = [
    'orcBoss :- ok we should go back now ',
    'orcBoss :- to the foot of the mountain',
    'orcBoss :- it has a high mana',
    'orcBoss :- i can easily create a portal there',
    'orcBoss :- lets go',
    'aibots :- not so quick',
    'aibots :- we will be taking revenge on u all',
    'aibots :- u guys took our leader',
    'aibots :- our commander',
    'aibots :- our ram',
    'aibots :- did u think we would just forgive like that?',
    'aibots :- we found a new leader and upon his orders',
    'aibots :- we shall take revenge ',
    'aibots :- we will invade the capital city of orcs',
    'aibots :- we will take over',
    'aibots :- we will overpower u all ',
    'aibots :- starting with u ',
    'aibots :- army attack',
    'orcBoss :- i just came back im weak right now ',
    'orcBoss :- i cant fight right now ',
    'orcBoss :- you will have to fight them alone',
    'System :- use your dogs they stand no chance against em',
    '(kitty sleeping peacefully in corner)',
    'Press R to summon dogs'
]

message20 = [
    'System :- we defeated the first few waves',
    'System :- but there is more waves',
    'System :- we should get out of this area',
    'System :- their army has thousands of bots',
    'System :- this wasnt even 1 percent ot their army',
    'System :- they are gonna attack the city soon',
    'System :- we must prepare the orc army ',
    'System :- its gonna be a all out war',
    'orcBoss :- we must quickly go to the city',
    'orcBoss :- and then to my castle',
    'orcBoss :- then we also have to provide ram to the orcs',
    'orcBoss :- the orcs will also be weakned like me',
    'orcBoss :- they will need time',
    'orcBoss :- to return to their full power',
    'orcBoss :- first we shoud return and then plan',
    'orcBoss :- and take care of any bots that we may find',
    'Kitty woke up'
]

message21 = [
    'orcBoss :- there is a lake in the way',
    'System :- last time we teleported over',
    'orcBoss :- fine then ill teleport u all',
    'Kitty :- meow',
    'orcBoss :- i wont forget u little kitty',
    'orcBoss :- ull be teleported as well',
    'orcBoss :- now get redy im about to teleport',
    'orcBoss :- and GO'
]

message22 = [
    'orcBoss :- that wasnt so difficult',
    'orcBoss :- i also feel some bots nearby',
    'orcBoss :- little one be ready for a fight',
    'orcBoss :- u got it',
    'Kitty :- meow'
]

message23 = [
    'orcBoss :- its time go fight',
    'orcBoss :- go defeat those bots'
]

message24 = [
    'orcBoss :- good job',
    'orcBoss :- u have improved quite alot',
    'orcBoss :- now lets speed up and get back'
]

message25 = [
    'orcBoss :- now that we have arrived here',
    'orcBoss :- i alredy feel so good',
    'orcBoss :- ive recovered the lost mana ',
    'orcBoss :- i should be able to fight',
    'orcBoss :- if we find ay more bots',
    'orcBoss :- i should teleport us now',
    'orcBoss :- here we go'
]

message26 = [
    'orcBoss :- it feels good to be back',
    'orcBoss :- lets enter the main city',
    'orcBoss :- through the travel highway',
    'System :- that isnt the gutter ? ',
    'orcBoss :- no that is a travel highway for faster travel',
    'orcBoss :- now lets enter it',
    'orcBoss :- little one u go first',
    'orcBoss :- we come after u',
    'orcBoss :- go left its near the red barn'
]

message27 = [
    'orcBoss :- thats it the little hole in the left',
    'orcBoss :- jump in',
    'While standing on the top of the hole press H'
]

message28 = [
    'orcBoss :- they are alredy this close to the city ?',
    'orcBoss :- the city is in some big danger',
    'orcBoss :- lets defeat them quickly',
    'orcBoss :- we will discuss a plan later'
]

message29 = [
    'orcBoss :- now that we have defeated them',
    'orcBoss :- lets discuss a plan',
    'orcBoss :- at first we were gonna prepare the army',
    'orcBoss :- but we clearly dont have enough time',
    'orcBoss :- the enemy is closing in quickly',
    'orcBoss :- so here is my plan',
    'orcBoss :- we split into two parts',
    'orcBoss :- i will stay at the city',
    'orcBoss :- to protect it',
    'orcBoss :- while you go into enemy territory',
    'orcBoss :- and launch attacks',
    'orcBoss :- try to buy as much time as u can',
    'orcBoss :- till then i will get the army redy',
    'orcBoss :- and we will launch a full scale attack',
    'orcBoss :- u dont have to attack them to buy time',
    'orcBoss :- u can do other things if u like',
    'orcBoss :- just buy us time',
    'orcBoss :- now ill go back to the city',
    'orcBoss :- while u guys figure out the enemy location',
    'orcBoss :- and execute the plan',
    'System :- got it ',
    'System :- we will get going then',
    'orcBoss :- ok good luck'
]

message30 = [
    'System :- he is gone',
    'System :- we should also leave',
    'System :- try to buy enough time',
    'Kitty :- meow',
    'NEXT PART COMING SOON'
]

message31 = [
    'System :- we should catch a ai bot alone',
    'System :- then interrogate him for the location',
    'System :- of the hideout',
    'Next Part Coming Soon'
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
                   # movement = True
                    currentSection = 'Message2'
                if currentSection == 'Message2' and messageIndex > len(message2) -1:
                    messageIndex = 0
                    dialogue = False
                   # movement = True
                    systemSpawn = True
                    currentSection = 'Message3'
                if currentSection == 'Message3' and messageIndex > len(message3) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message4'
                if currentSection == 'Message4' and messageIndex > len(message4) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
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
                   # dialogue = False
                    movement = True
                    currentSection = 'Spell'
                if currentSection == 'Spell' and messageIndex > len(spell) -1:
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
                    backgroundState = 'New11'
                    currentSection = 'Message11'
                if currentSection == 'Message11' and messageIndex > len(message11) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message12'
                if currentSection == 'Message12' and messageIndex > len(message12) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message13'
                if currentSection == 'Message13' and messageIndex > len(message13) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message14'
                if currentSection == 'Message14' and messageIndex > len(message14) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message15'
                if currentSection == 'Message15' and messageIndex > len(message15) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    kittySpawn = True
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
                    catFollowing = True
                    currentSection = 'Message18'
                if currentSection == 'Message18' and messageIndex > len(message18) -1:
                    messageIndex = 0
                   # dialogue = False
                    movement = True
                    backgroundState = 'New11'
                   # cantGoDown = True
                    dontGoDown = True
                    currentSection = 'Message19'
                if currentSection == 'Message19' and messageIndex > len(message19) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    waves = True
                    kitty.ox = 0
                    catFollowing = False
                    currentSection = 'Message20'
                if currentSection == 'Message20' and messageIndex > len(message20) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    catFollowing = True
                    orcBossFollowing = True
                    currentSection = 'Message21'
                if currentSection == 'Message21' and messageIndex > len(message21) -1:
                    messageIndex = 0
                    currentSection = 'Message22'
                if currentSection == 'Message22' and messageIndex > len(message22) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message23'
                if currentSection == 'Message23' and messageIndex > len(message23) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    waves = True
                    catFollowing = False
                    orcBossFollowing = False
                    orcBoss.ox = 750
                    orcBoss.orcVelocityX = 0
                    kitty.ox = 700
                    kitty.orcVelocityX = 0
                    currentSection = 'Message24'
                if currentSection == 'Message24' and messageIndex > len(message24) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    catFollowing = True
                    orcBossFollowing = True
                    currentSection = 'Message25'
                if currentSection == 'Message25' and messageIndex > len(message25) -1:
                    messageIndex = 0
                    backgroundState = 'back7'
                    currentSection = 'Message26'
                if currentSection == 'Message26' and messageIndex > len(message26) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message27'
                if currentSection == 'Message27' and messageIndex > len(message27) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    currentSection = 'Message28'
                if currentSection == 'Message28' and messageIndex > len(message28) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    orcBossFight = True
                    waveAmount = 20
                    waves = True
                    currentSection = 'Message29'
                if currentSection == 'Message29' and messageIndex > len(message29) -1:
                    messageIndex = 0
                    dialogue = False
                    movement = True
                    orcBossFollowing = False
                    orcBossGoOut = True
                    currentSection = 'Message30'
                if currentSection == 'Message30' and messageIndex > len(message30) -1:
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

                if event.key == pygame.K_e and downwardLunge == True and player.y < 500:
                    Weapons.downwardLunge(player)
                    downwardLunge = False

                if event.key == pygame.K_g:
                    if player.playerRect.colliderect(doorRect) and backgroundState == 'New13':
                        backgroundState = 'New14'
                        player.x = 750
                        system.x = 900
                    if player.playerRect.colliderect(gutterRect) and backgroundState == 'back6':
                        backgroundState = 'back5'
                        player.x = 600
                        system.x = 650
                        if kittySpawn == True:
                            kitty.ox = 700
                        if orcBossSpawn == True:
                            orcBoss.ox = 750


                if event.key == pygame.K_l and orcBossSpawn == False and backgroundState == 'New14':
                    if currentSection == 'Message14':
                        orcBossSpawn = True
                        dialogue = True

                if event.key == pygame.K_p and kitty.petting == False:
                    if player.playerRect.colliderect(kitty.petRect):
                        kitty.pet()
                        if currentSection == 'Message17' and dialogue == False:
                            dialogue = True
                       # print('Pettingggg')
                if event.key == pygame.K_r and assistance == True:
                    Weapons.assist(player)

    screen.fill((0, 0, 0))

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
    if dialogue == True and currentSection == 'Spell':
        currentMessage = spell[messageIndex]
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
    if dialogue == True and currentSection == 'Message18':
        currentMessage = message18[messageIndex]
    if dialogue == True and currentSection == 'Message19':
        currentMessage = message19[messageIndex]
    if dialogue == True and currentSection == 'Message20':
        currentMessage = message20[messageIndex]
    if dialogue == True and currentSection == 'Message21':
        currentMessage = message21[messageIndex]
        if currentMessage == 'orcBoss :- and GO':
            backgroundState = 'New4'
            player.x = 200
            system.x = 250
            kitty.ox = 300
            orcBoss.ox = 350
    if dialogue == True and currentSection == 'Message22':
        currentMessage = message22[messageIndex]
    if dialogue == True and currentSection == 'Message23':
        currentMessage = message23[messageIndex]
    if dialogue == True and currentSection == 'Message24':
        currentMessage = message24[messageIndex]
    if dialogue == True and currentSection == 'Message25':
        currentMessage = message25[messageIndex]
    if dialogue == True and currentSection == 'Message26':
        currentMessage = message26[messageIndex]
    if dialogue == True and currentSection == 'Message27':
        currentMessage = message27[messageIndex]
    if dialogue == True and currentSection == 'Message28':
        currentMessage = message28[messageIndex]
    if dialogue == True and currentSection == 'Message29':
        currentMessage = message29[messageIndex]
    if dialogue == True and currentSection == 'Message30':
        currentMessage = message30[messageIndex]

   # print(backgroundState)
   # print(player.x, player.y)
   # print(currentSection)

    if allDead == True and (waves == False and endlessWaves == False):
        if backgroundState == 'School5':
            if bookDraw == False:
                if player.x < 0:
                    player.x = 0
                if player.x > 750:
                    backgroundState = 'School4'
                    player.x = 0
                    system.x = -100
                    if kittySpawn == True:
                        kitty.ox = -100
                    if orcBossSpawn == True:
                        orcBoss.ox = -150
            if bookDraw == True:
                if player.x < 0:
                    player.x = 0
                if player.x > 750:
                    player.x = 750
        if backgroundState == 'School5':
            if player.x < 0:
                backgroundState = 'School4'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'School3'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'School4':
            if player.x < 0:
                backgroundState = 'School5'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'School3'
                player.x = 640
                system.x = 750
                if kittySpawn == True:
                    kitty.ox = 750
                if orcBossSpawn == True:
                    orcBoss.ox = 800
        if backgroundState == 'School3':
            if player.x < 0:
                backgroundState = 'School2'
                player.x = 440
                system.x = 400
                if kittySpawn == True:
                    kitty.ox = 400
                if orcBossSpawn == True:
                    orcBoss.ox = 450
            if player.x > 750:
                player.x = 750
        if backgroundState == 'School2':
            if currentSection == 'Message25':
                canGoBack = True
            if canGoBack == True and player.x < 0:
                backgroundState = 'School1'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if currentSection == 'Message5' and dialogue == False:
                dialogue = True
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'New1'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New1':
            if currentSection == 'Message6':
                dialogue = True
            if player.x < 0:
                backgroundState = 'School2'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'New2'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New2':
            if currentSection == 'Message23' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'New1'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'New3'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150

        if backgroundState == 'New3':
            if player.x < 0:
                backgroundState = 'New2'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 700
                    kitty.orcVelocityX = 0
                if orcBossSpawn == True:
                    orcBoss.ox = 750
                    orcBoss.orcVelocityX = 0
            if player.x > 750:
                backgroundState = 'New4'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New4':
            if currentSection == 'Message7' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'New3'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
           # if player.x > 432:
            #    player.x = 432
        if backgroundState == 'New5':
            if currentSection == 'Message21' and dialogue == False:
                dialogue = True
            if player.x < 342:
                player.x = 342
            if player.x > 750:
                backgroundState = 'New6'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New6':
            if player.x < 0:
                backgroundState = 'New5'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'New7'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New7':
            if player.x < 0:
                backgroundState = 'New6'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'New8'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New8':
            if player.x < 0:
                backgroundState = 'New7'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'New9'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New9':
            if player.x < 0:
                backgroundState = 'New8'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'New10'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New10':
            if currentSection == 'Message9' and dialogue == False:
                dialogue = True
            if currentSection == 'Message10' and dialogue == False:
                thinkingCounter += 1
                if thinkingCounter > 75:
                    thinkingCounter = 0
                    dialogue = True
            if player.x < 0:
                backgroundState = 'New9'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                player.x = 750
        if backgroundState == 'New11':
            if currentSection == 'Message11' and dialogue == False:
                dialogue = True
            if currentSection != 'Message12':
                if player.x < 0:
                    backgroundState = 'New9'
                    player.x = 750
                    system.x = 900
                    if kittySpawn == True:
                        kitty.ox = 900
                    if orcBossSpawn == True:
                        orcBoss.ox = 1000
            if currentSection == 'Message12':
                if player.x < 0:
                    player.x = 0
            if player.x > 750:
                player.x = 750
            if player.y > 680:
                backgroundState = 'New12'
                player.y = 0
                system.y = 0
                if kittySpawn == True:
                    kitty.ox = 0
                if orcBossSpawn == True:
                    orcBoss.ox = 0
        if backgroundState == 'New12':
            if currentSection == 'Message15' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'New13'
                player.x = 750
                system.x = 900
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                player.x= 750
        if backgroundState == 'New13':
            if currentSection == 'Message12' and dialogue == False:
                dialogue = True
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'New12'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -100
                if orcBossSpawn == True:
                    orcBoss.ox = -150
        if backgroundState == 'New14':
            if currentSection == 'Message13' and dialogue == False:
                dialogue = True
            if player.x < 0:
                player.x = 0
            if player.x > 750: 
                backgroundState = 'New13'
                player.x = 200
                system.x = 150
                if kittySpawn == True:
                    kitty.ox = 150
                if orcBossSpawn == True:
                    orcBoss.ox = 150
        if backgroundState == 'School1':
            if player.x > 750:
                backgroundState = 'School2'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
            if player.x < 0:
                backgroundState = 'FactoryDestroyed'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
        if backgroundState == 'FactoryDestroyed':
            if player.x < 0:
                backgroundState = 'Bottom2'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'School1'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
        if backgroundState == 'Bottom2':
            if player.x < 0:
                backgroundState = 'Bottom1'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'FactoryDestroyed'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
        if backgroundState == 'Bottom1':
            if player.x < 0:
                backgroundState = 'Mountain1'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'Bottom2'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
        if backgroundState == 'Mountain1':
            if currentSection == 'Message25' and dialogue == False:
                dialogue = True
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'Bottom1'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200

        if backgroundState == 'back7':
            if currentSection == 'Message26' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'back6'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                player.x = 750
        if backgroundState == 'back6':
            if currentSection == 'Message27' and dialogue == False:
                dialogue = True
            if player.x < 0:
               # backgroundState = 'back5'
               # player.x = 750
               # system.x = 800
               # if kittySpawn == True:
               #     kitty.ox = 900
               # if orcBossSpawn == True:
               #     orcBoss.ox = 1000
               player.x = 0

            if player.x > 750:
                backgroundState = 'back7'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
        if backgroundState == 'back5':
            if player.x < 0:
                backgroundState = 'back4'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'back6'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
               # player.x = 750
        if backgroundState == 'back4':
            if player.x < 0:
                backgroundState = 'back3'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'back5'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
        if backgroundState == 'back3':
            if currentSection == 'Message28' and dialogue == False:
                dialogue = True
            if player.x < 0:
                backgroundState = 'back2'
                player.x = 750
                system.x = 800
                if kittySpawn == True:
                    kitty.ox = 900
                if orcBossSpawn == True:
                    orcBoss.ox = 1000
            if player.x > 750:
                backgroundState = 'back4'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200
        if backgroundState == 'back2':
            if player.x < 0:
                player.x = 0
            if player.x > 750:
                backgroundState = 'back3'
                player.x = 0
                system.x = -100
                if kittySpawn == True:
                    kitty.ox = -150
                if orcBossSpawn == True:
                    orcBoss.ox = -200


    if allDead == False:
        if player.x < 0:
            player.x = 0
        if player.x > 750:
            player.x = 750

    if dialogue == True:
        Weapons.wolvesSpawn = False

    if dontGoDown == True:
        if backgroundState == 'New11':
            cantGoDown = True
        if backgroundState != 'New11':
            cantGoDown = False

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

    if currentSection == 'Message9' and hasTeleported == False:
        teleport = True
        hasTeleported = True

    if currentSection == 'Message8':
        thinkingCounter += 1
        if thinkingCounter > 75:
            thinkingCounter = 0
            dialogue = True

    key = pygame.key.get_pressed()
    text = gameFont.render(f"Health: {player.health}", True, (255, 255, 255))

    backgroundDraw = bg.draw(screen, backgroundState)

    if key[pygame.K_v]:
        Weapons.spear(player) 

    if movement == True:
        player.move(key, backgroundState)
        player.playerDirection(key)

    if backgroundState == 'New11':
        if cantGoDown == True:
            if player.y > 500:
                player.y = 500
                player.y_velocity = 0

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
        Weapons.wolvesSpawn = False
        Weapons.wolves.clear()

        lunge = True
        attack = False
        lungeCounter = 0
        stabby = True
        stabbyCounter = 0
        maceCounter = 0
        downwardLunge = True
        orbital = True
        stab = True
        assistance = True

        for i, ai in enumerate(allAi):
            ai.reset()
            aiSpawns[i] = False
        orc_List.clear()
        AiSpawnAll = False
        allDead = True
        waves = False
        endlessWaves = False
        waveAmount = 10
        aiWaves = 0
        hideAi = False
        aiHostility = True

        hostility = False
        system = friendlySystem.System(400, 250, player)
        systemSpawn = False
        systemhasappeared = False
        isFollowing = False
        following = False

        orcBoss = type(orcBoss)(450, 425, 6000, 150, 150)
        orcBossSpawn = False
        orcBossFollowing = False
        orcBossFight = False
        orcBossGoOut = False

        kitty = type(kitty)(600, 475, 100000, 2.5, hostility)
        kittySpawn = False
        catFollowing = False

        bookDraw = True
        canGoBack = False
        cantGoDown = False
        dontGoDown = False
        thinkingCounter = 0
        change = False

        tp = phaseBreak.teleport(400, 250)
        teleport = False
        hasTeleported = False
        tpCounter = 0

        messageIndex = 0
        currentSection = 'Message1'
        currentMessage = message1[0]
        backgroundState = 'School5'
        dialogue = True
        movement = False
        castleMusic = False

        Dead = False

    if not hideAi:
        if waves:
            if allDead:
                if aiWaves < waveAmount:
                    AiSpawnAll = True
                    aiWaves += 1
                else:
                    waves = False
                    aiWaves = 0
                    dialogue = True

        if endlessWaves:
            for i in range(len(allAi)):
                if not aiSpawns[i]:
                    allAi[i].reset()
                    aiSpawns[i] = True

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
                    ai.approach(player, aiHostility)
                    ai.attack(player, aiHostility)
                    ai.attackDog(Weapons.wolves)
                    ai.restriction(True)
                    ai.update()
                    ai.Draw(screen)
                    if ai not in orc_List:
                        orc_List.append(ai)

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

    if teleport == True:
        dt = clock.tick(60) / 1000.0
        tp.update()
        tp.liftplayer(player)
        tp.animation(screen, dt)
        tp.fade_out(screen, dt)

    if tp.fading_out and teleport == True:
        backgroundState = 'New5'
    
    if tp.animation_done and teleport == True:
        tpCounter += 1
        # print(tpCounter)

    if tpCounter >= 150:
        tpCounter = 0 
        teleport = False

    player.playerUpdate()
    if movement == True:
        if orbital == True:
            if key[pygame.K_s] and Weapons.orbitalStarted != True:
                Weapons.rod()
            if key[pygame.K_q]:
                Weapons.stabShot(orc_List, player)
    if kittySpawn == True:
        if currentSection == 'Message16' and dialogue == False:
            dialogue = True
       # kitty.smartMove(player)
        kitty.follow(catFollowing, player)
        kitty.update()
       # kitty.attack(player)
        kitty.draw(screen)
    if catFollowing == True and backgroundState == 'New12' and currentSection == 'Message18':
        orcBossSpawn = True
        dialogue = True

    if backgroundState != 'New14' and currentSection == 'Message15':
        orcBossSpawn = False
        orcBoss.ox = 30
    if systemSpawn == True:
        system.follow(following)
        if systemhasappeared == False:
            system.startAppear()
            systemhasappeared = True
        if system.appearing == False and isFollowing == False:
            following = True
            dialogue = True
            isFollowing = True
        system.update()
        system.draw(screen)

    if bookDraw == True:
        screen.blit(bookD, (450, 525))

        if player.playerRect.colliderect(bookRect):
            bookDraw = False
            dialogue = True

    bg.collision(backgroundState, player)
    player.playerDisplay(screen)
    Weapons.draw(screen, player)

    if orcBossSpawn == True:
        if orcBossFight == True:
            orcBossFollowing = False
            orcBoss.massacre(orc_List)
            print(orcBoss.ox)

        orcBoss.following(player, orcBossFollowing)
        orcBoss.goTo(-250, 452, orcBossGoOut)
        orcBoss.update()
        orcBoss.draw(screen)
        if orcBoss.ox < -240:
            orcBossSpawn = False
            dialogue = True
    
   # pygame.draw.rect(screen, (0, 255, 0), doorRect, 2)
   # pygame.draw.rect(screen, (0, 255, 0), bookRect, 2)
   # pygame.draw.rect(screen, (0, 255, 0), gutterRect, 2)

    if currentSection == 'End':
        Running = False

    if dialogue == True:
            screen.blit(dialogueBox, (50, 510))
            textSurface = gameFont.render(currentMessage, True, (255, 255, 255))
            screen.blit(textSurface, (80, 535))
    screen.blit(text, (20, 20))
    pygame.display.flip()  
    clock.tick(60)