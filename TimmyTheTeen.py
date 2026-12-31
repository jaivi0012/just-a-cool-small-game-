import pygame
import math
import random

# heil yea lil timmy let go the new leader of the ai bots

class Timmy:
    def __init__(self, x, y, health):
        self.ox = x
        self.oy = y
        self.health = health
        self.moving = False
        self.friction = 0.9
        self.speed = 8
        self.orcVelocityX = 0
        self.orcVelocityY = 0
        self.height = 250
        self.width = 250
        self.boost = 0
        self.accel = 0
        self.startX = x
        self.startY = y
        self.oldX = x
        self.oldY = y
        self.FullpowerTrigger = self.health / 2
        self.isOnFullpower = False

        self.attackDamage = 70 #nerfed #nerfed again # nerf no 3
        self.ultimateAttack = 300 #nerfed #nerfed again # nerf no 3
        self.cooldownNormal = 30
        self.cooldownNormalCounter = 0
        self.cooldownUltimate = 50 # nerfed
        self.cooldownUltimateCounter = 0
        self.hasAttacked = False
        self.canUseUltimate = False
       # self.whatWasTheAttack = 'Normal'

        self.onGround = True
        self.whereTfIsHe = 'thePlaceWhereHeWasBefore'
        self.direction = 'Right'

        self.RawImages = [
            pygame.image.load('swordSprites/sword_run_0017.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0018.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0019.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0020.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0021.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0022.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0023.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_run_0024.png').convert_alpha()
        ]

        self.normalAttackRawImg = [
            pygame.image.load('swordSprites/sword_air_attack_0062.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_air_attack_0063.png').convert_alpha(),
            pygame.image.load('swordSprites/sword_air_attack_0064.png').convert_alpha()
        ]
        self.atak = []
        self.normalAttackScaled = []
        self.normalAttackFlipped = []

        for i in range(len(self.normalAttackRawImg)):
            self.atak = pygame.transform.scale(self.normalAttackRawImg[i], (self.width, self.height))
            self.normalAttackScaled.append(self.atak)

        for i in range(len(self.normalAttackScaled)):
            self.atak = pygame.transform.flip(self.normalAttackScaled[i], True, False)
            self.normalAttackFlipped.append(self.atak)
        
        self.normalAnimationIndex = 0
        self.normalAnimationSpeed = 7
        self.normalAnimationCounter = 0

        self.animationIndex = 0
        self.animationSpeed = 4
        self.animationCounter = 0
        self.takeAPause = False
        self.moving = False

        self.goNear = False
        self.runAway = False
        self.maintainDistance = False
        self.standStill = True
        self.isStill = False
        self.moveTo = 'Left'
        
        self.boostTimer = 0
        self.StillCounter = 0
        self.left_wall = 0
        self.right_wall = 800    
        self.wall_margin = 150   
        self.boost_speed = 15
        self.boost_duration = 12
        self.buff = 15

        self.playerGoinUp = False
        self.playerCominDown = False
        self.playerOnGround = False
        self.playerDirectlyAbove = False
        self.whatToDo = 'Track'
        self.playerDirection = 'Left'
        self.hasTracked = False
        self.hasActed = False
        self.playerOldX = 0
        self.DistanceInBetween = 0
        self.playerOldY = 0
        self.DownDiff = 0
        self.isAttacking = False

        self.Scaled = []
        self.Flipped = []
        self.choosenOne = self.Scaled
        self.bigBoi = None
        self.spinEmUp = None
        self.accel = self.speed * (1 - self.friction)
        self.ground = 450

        self.isUpNow = False
        self.hasgoneDown = False
        self.applygravity = False

        self.orcRect = pygame.Rect(0, 0, self.width - 160, self.height - 160)

       # for i in len(self.RawImages):
       # this is what i came up with but after a not so thorough reserch ive came to find out that
       # im supposed to use range(len(self.RawImages)) 
        for i in range(len(self.RawImages)):
            self.bigBoi = pygame.transform.scale(self.RawImages[i], (self.width, self.height))
            self.Scaled.append(self.bigBoi)
        
        for i in range(len(self.Scaled)):
            self.spinEmUp = pygame.transform.flip(self.Scaled[i], True, False)
            self.Flipped.append(self.spinEmUp)
       # i think i should stop using such absurd variable names

        self.dra = self.choosenOne[0]
       # some bugs fixed now lets add more shyt
       # i just forgot what i was gonna do gotta figure it out again
       # i think i was working on the attacking portion

    def attackAnim(self):
        if not self.isAttacking:
            return

        frames = (
            self.normalAttackScaled
            if self.direction == 'Right'
            else self.normalAttackFlipped
        )

        self.dra = frames[self.normalAnimationIndex]
        self.normalAnimationCounter += 1

        if self.normalAnimationCounter >= self.normalAnimationSpeed:
            self.normalAnimationCounter = 0
            self.normalAnimationIndex += 1

            if self.normalAnimationIndex >= len(frames):
                self.normalAnimationIndex = 0
                self.isAttacking = False
                self.choosenOne = (
                    self.Flipped if self.direction == 'Left' else self.Scaled
                )
                self.dra = self.choosenOne[self.animationIndex]


    def move(self, targetX, targetY):

        if targetX > self.ox:
            self.orcVelocityX += self.accel
        if targetX < self.ox:
            self.orcVelocityX -= self.accel

        self.orcVelocityX *= self.friction
    # holy shi my spotify throwin banger after banger
    # maybe try Art of Guitar  

    def keepTrackOfPlayer(self, player):
        self.DistanceInBetween = player.playerRect.centerx - self.orcRect.centerx

        if self.hasTracked == True and self.whatToDo == 'Track':
            self.whatToDo = 'Decide'
            self.hasTracked = False
        if self.hasActed == True and self.whatToDo == 'Decide':
            self.whatToDo = 'Track'
            self.hasActed = False

        if self.whatToDo == 'Track':
            self.DownDiff = player.y - self.playerOldY
            self.playerOldX = player.x
            self.playerOldY = player.y
            self.hasTracked = True

        if self.whatToDo == 'Decide':
            if self.playerOldX > player.x:
                self.playerDirection = 'Left'
            if self.playerOldX < player.x:
                self.playerDirection = 'Right'

            if self.playerOldY > player.y:
                self.playerCominDown = False
                self.playerGoinUp = True
                self.playerOnGround = False
            if self.playerOldY < player.y:
                self.playerCominDown = True
                self.playerGoinUp = False
                self.playerOnGround = False
            if self.playerOldY == player.y:
                self.playerCominDown = False
                self.playerGoinUp = False
                self.playerOnGround = True
                self.playerDirectlyAbove = False

            if self.playerOnGround == False and (self.playerCominDown == True or self.playerGoinUp == True):
                if -75 <= self.DistanceInBetween <= 75:
                    self.playerDirectlyAbove = True

            if self.health < self.FullpowerTrigger:
                if self.isOnFullpower == False:
                    self.buff = 20
                    self.height = 250
                    self.attackDamage = 60
                    self.ultimateAttack = 250
                    self.cooldownNormal = 25
                    self.cooldownUltimate = 35
                    self.canUseUltimate = True
                    self.speed = 9
                    self.isOnFullpower = True
            self.hasActed = True

# music im hearin rn be like

#..::::::-=-====+++=+++++==+=====+++****++****++************++*******%=-:..:=*+++++*********#***++++=
#:::::--==+*****##%##%@@@####***####%%%%%%%#%###%%#%%%###############@++=:.::=@##################**++
#::----=+++***###%%@##%@%%%%@@@%%@@#*+++++#@%%###%%%@@%%%%%%%%@*+=-:-++++=:::-+@%%%%%%#####%%%%****+=
#:--===++*##*#@@@@@@%#@@@%%%@@@@@@*++==-=*++%%##%%%%@@@@@@%%%%@%**+=:::===-::::#@%%%%%%%%%%%%%##***++
#-===+*++***##%@@%@@%%@@%%%@@@@@%******+=-++*%####%%@@@@@@@%%###+==--::::==:::-*@%%%%%%%%%%%####****+
#-=====+++*###%@@@@@@@@@@@@@@@@@#*%@@%%%*==+=*%###%@@@@@%*=----:=-::---::::::.:+@%%%%%@@@@%%#####****
#-=+++++**####%@@@@@@@@@@@@@@@@@@@@@@@%###+**=+%%%@@#*+=========--:....::::::::=#%@@@@@@@@@@%%%#*****
#-+++++++*###@@@@%%@@@@@@@@@@@@%%@@@@@@%###*#+-=*#+===========----:.......:::::::-=*#@@@@@@%%%%#*****
#-+++++++**###%%@@@@@@@@@@@@@@@@@@@@@@@@%#*#%#=-------==+++++=-:.  ...... ..:::::..:-=#@@@@@@%%%####*
#-==++****###%%@@@@@@@@@@@%%%@@#%@@@@@@@@%#*%@*==----=+*%##*+====---:.      .::::...::-+%@@@@@%@@%##*
#-+++*****###%%%@@@@%%%@%%#%%@@@%@@@@@%@@@@%%@#*=--==+#%%#*+++====----::.   .::::...::-+*%@@%@@%%@@%#
#-=++*****######%@%%@###%%##%@@@%%%%%%@@@@@@%@%*+==+++*****++===-:--===::::::--:::::::::=*%@@@@@@@%%#
#=++++*###**###%@@@%####**##%@@%#%%@@@@@@@@@%%@%****++**++++===-=%@@@@@%#=:::::::....   .=+%@@@@@@%%#
#=***+++++*###%@@@@##**###*#%@@@**#@@@%@@@@@@@@@##**++=======--#%-..:@@@%#+:.... .     ...:+@@@@@@%%%
#-=======+***######*#%%%%###%%@@%**#@@%@@@##%@@@%#*++=======--+@=#- .#@@@%#-:---+#*+-:....:-#@@@@%%##
#---+*=======++******##%%%%%@@@@@%#+#%@@@@%*+%%##*++==---=----#@%::=*@@@@%%**@+  -%#+=:.:-==*@@@@@###
#::---==-==-===++++**##%%%##%%%@@@%*+#@%##+=+%#*+++==----=----*@@@@@@@@@@%#++-:.:=%%*+=::::-+@@@@%###
#::::----=====+++++****#####%%%@@@@#*++*##+==#*+======--=--==+*+*%@@@@@@%*=-%@%#%@@%#+=.::::=%@@@@%%#
#-===---+**=-==+++++*#%#####%%%@@@@@%*+++#%##+======--------------=*#%###%%*+%@@@%%#*+-..:::+%@@@%%%#
#:==-----==---====+++****###%%%%@@@@@@#***+==---====---::---:..:=+*##@@@@@%#+==+**++=-...::=+%@@@%%%#
#::---==-::-----==+*******##%%%%%@@@@@@@%*+=::.:=------:----:::-.-*%%@@@@%%%*+=:.::::::...:-+%@@%%%#*
#::------:------==+####**##%%%%%%%%%%@@@@@%+-::------------:::-=. ..=#%@@%%%#*==:....::::--=*%%%####*
#.:::::::-----=====++****####%%%%##%%%@@@@@#=----::---:::---:::=:    ..-+*%%%#=+=:....::---+%%####**#
#.......:::-=-======++*****###%%%%##%%%%%%@@*=-::::::::::::--+*++:........:-====::..::::==+#%#***++++
#...::::::::----:--==+++++*###%%####%%%%%%%%%*+=--::::::::=++***++-:::....-::---::::::--=*%%#**+++===
# ......:::::--:-----===+++*##########%%%%%%%@%*+=--::::===+++**+++=--:::-:::------===+*#%##**+*++===
# ......:::::::-----===++++**#*###%%%%%%%%%%@@@@%#*+---========++==+**++=::------===+*%@@%%##**##+===
# .......:::::-----==++******######%%%%%%%@@@@@@@@%*+=====-=-------------------==+*#%@@@@@@%####**++=
# ........:::-----===+++*****###%%%%%@@@@@@@@@@@@@@@%*+==---------:::-:::::----+*%@@@@@@@@@@@%%##***+
# .......::::----==+++++*****###%%%%%%%%%%%%###****+++=-------:::::::::::::::---=+***#%%%%@@@@@%%%#**
#........:::::--=======++++*****###%%#***++++===++===------==:::...........:::----==++++*****##*****+

# squint ur eyes to see 
# hope i dont get banned for this
# if ths violates some rule then warn me ill take it down
# dont ban me plzz

    def trigger_boost(self, player):
        near_left = self.ox <= self.left_wall + self.wall_margin
        near_right = (self.ox + self.width) >= self.right_wall - self.wall_margin

        if near_left:
            self.boost = self.boost_speed + self.buff # buffed
        elif near_right:        # agility mufka
            self.boost = -self.boost_speed - self.buff # buffed
        else:     
            direction_sign = 1 if self.DistanceInBetween >= 0 else -1
            self.boost = direction_sign * self.boost_speed

        self.boostTimer = self.boost_duration

    def usingBrainToMoveCuzHeHasAFukinMace(self, player):
    # im boutta make Timmy a masterbaiter he will bait player then go and attack player if they miss
        if self.playerDirectlyAbove == True:
            if self.playerGoinUp == True:
                self.runAway = True
                self.goNear = False
                self.maintainDistance = False
                self.standStill = False

            if self.playerCominDown == True:
                self.runAway = False
                self.goNear = False
                self.maintainDistance = True
                self.standStill = False

                if self.DownDiff < 20 and self.DownDiff > 10:
                    pass
                    #timmy works line normal baiting like the master he is
                if self.DownDiff < 100 and self.DownDiff > 60:
                    # aw hell naw timmy scrap ur baiting get the fuck out oot of the player range
                    self.runAway = True
                    self.goNear = False
                    self.maintainDistance = False
                    self.standStill = False
                    self.trigger_boost(player)

            if self.canUseUltimate == True and self.playerCominDown == True:
                if self.isStill == False:
                    self.runAway = False
                    self.goNear = False
                    self.maintainDistance = False
                    self.standStill = True
                    self.isStill = True

                if self.isStill == True:
                    self.StillCounter += 1

                    if self.StillCounter > 20:
                        self.StillCounter = 0
                        self.isStill = False
                        self.runAway = False
                        self.goNear = True
                        self.maintainDistance = False
                        self.standStill = False
                        self.trigger_boost(player)

        if self.playerOnGround == True:
            self.runAway = False
            self.goNear = True
            self.maintainDistance = False
            self.standStill = False

        if self.runAway == True:
           # if self.DistanceInBetween > 0:
            #    self.orcVelocityX -= self.accel
           # if self.DistanceInBetween < 0:
            #    self.orcVelocityX += self.accel

            # ill recreate this because with this Timmy ca get trapped in a corner

            if self.DistanceInBetween > 0:
                self.moveTo = 'Left'
                if self.ox <= self.left_wall + 150:
                    self.moveTo = 'Right'
            elif self.DistanceInBetween < 0:
                self.moveTo = 'Right'
                if self.ox + self.width >= self.right_wall - 150:
                    self.moveTo = 'Left'

            if self.moveTo == 'Right':
                self.orcVelocityX += self.accel
            if self.moveTo == 'Left':
                self.orcVelocityX -= self.accel

# after much struggle and after cooking my brain to a medium rare i can say that i think that it is done now



# this is incomplete and a lil too basic ill go sleep for now its 2:30 and i got 30 mins less than my goal so its not too bad
# next time ill make it so if while runningAway or maintianing distance if Timmy runs into a wall it will switch directions and go the other way to avoid getting trapped in a corner
# this is untested ill test it next time as well

        if self.goNear == True:
            if self.DistanceInBetween > 30:
                self.orcVelocityX += self.accel
            elif self.DistanceInBetween < -30:
                self.orcVelocityX -= self.accel
            else:
                self.orcVelocityX *= 0.5 


        if self.maintainDistance == True:
            if self.DistanceInBetween > 0:
                #Right
                # this if fryin my brain and my prode wont let me look it up i better lock in  and figure it out
                if self.DistanceInBetween > 160:
                    self.orcVelocityX += self.accel
                if self.DistanceInBetween < 130:
                    self.orcVelocityX -= self.accel    

               # if self.moveTo == 'Right':
                #    self.orcVelocityX += self.accel
               # if self.moveTo == 'Left' :
                #    self.orcVelocityX -= self.accel

            if self.DistanceInBetween < 0:
                #Left
                if self.DistanceInBetween < -160:
                    self.orcVelocityX -= self.accel
                if self.DistanceInBetween > -130:
                    self.orcVelocityX += self.accel


        if self.standStill == True:
        # stand there do nothin thats why they call u the master of baiting the masterbaiter
            pass

        self.orcVelocityX *= self.friction

    def rushInAndAttack(self, player):
       # self.move(player.x, player.y)
       # just discovered that i can call functions inside other functions 
       # my phone died it took my music with it i dont wanna work now :(
       # ITS BACK UPP HELL YEAA 2 hours to go before i can sleep its 12:38 in the night rn
        if not self.canUseUltimate:
            self.cooldownUltimateCounter += 1
            if self.cooldownUltimateCounter >= self.cooldownUltimate:
                self.cooldownUltimateCounter = 0
                self.canUseUltimate = True

        if self.hasAttacked:
            self.cooldownNormalCounter += 1
            if self.cooldownNormalCounter >= self.cooldownNormal:
                self.cooldownNormalCounter = 0
                self.hasAttacked = False

        if self.orcRect.colliderect(player.playerRect) and not self.hasAttacked:
            self.isAttacking = True
            self.normalAnimationIndex = 0
            self.normalAnimationCounter = 0

            if self.canUseUltimate:
                player.health -= self.ultimateAttack
                self.cooldownUltimateCounter = 0
                self.canUseUltimate = False
            else:
                player.health -= self.attackDamage

            self.cooldownNormalCounter = 0
            self.hasAttacked = True

    def update(self):
        self.oldX = self.ox
        self.oldY = self.oy

        self.ox += self.orcVelocityX + self.boost
        self.oy += self.orcVelocityY

        min_x = -80
        max_x = self.right_wall - self.width + 80

        if self.ox < min_x:
            self.ox = min_x
            self.orcVelocityX = 0
            if self.boost < 0:
                self.boost = 0
                self.boostTimer = 0
        elif self.ox > max_x:
            self.ox = max_x
            self.orcVelocityX = 0
            if self.boost > 0:
                self.boost = 0
                self.boostTimer = 0

        if self.oldX > self.ox:
            self.direction = 'Left'
            self.moving = True
            self.choosenOne = self.Flipped
        if self.oldX < self.ox:
            self.direction = 'Right'
            self.moving = True
            self.choosenOne = self.Scaled
        if self.oldX == self.ox:
            self.moving = False

        if self.oldY == self.oy:
            self.whereTfIsHe = 'thePlaceWhereHeWasBefore'
        if self.oldY > self.oy:
            self.whereTfIsHe = 'aboveYou'
        if self.oldY < self.oy:
            self.whereTfIsHe = 'belowYou'

        if self.boostTimer > 0:
            self.boostTimer -= 1
            self.boost *= 0.85
        else:
            self.boost = 0

        self.orcRect.center = (self.ox + self.width / 2, self.oy + self.height / 2 + 20)
        
        if self.isAttacking:
            self.attackAnim()
        elif self.moving:
            if not self.takeAPause:
                self.animationIndex = (self.animationIndex + 1) % len(self.choosenOne)
                self.dra = self.choosenOne[self.animationIndex]
                self.takeAPause = True
            else:
                self.animationCounter += 1
                if self.animationCounter > self.animationSpeed:
                    self.animationCounter = 0
                    self.takeAPause = False
#    def enteranceAnimation(self, screen):
 #       if self.isUpNow == False:
  #          self.oy = -100
   #         self.isUpNow = True
#
 #       if self.hasgoneDown == False and self.applygravity == False:
  #          self.applygravity = True
#
 #       if self.oy > self.ground and self.applygravity == True:
  #          self.applygravity = False
   #         self.orcVelocityY = 0
    #        self.oy = self.ground
     #       self.hasgoneDown = True
#
 #       if self.applygravity == True:
  #          self.orcVelocityY += (self.accel * self.accel)
   #         self.orcVelocityY *= self.friction

# i shanged my mind and now i dont think i will continue mking this 


    def draw(self, screen):
        screen.blit(self.dra, (self.ox, self.oy))
        pygame.draw.rect(screen, (0, 255, 0), self.orcRect, 2)
