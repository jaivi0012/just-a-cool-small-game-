import pygame
import math

class evilCat:
    # cat has only one rule. 
    # cat only attacks a enemy once never twice
    def __init__(self, ox, oy , health , speed, hostility):

        self.ox = ox
        self.oy = oy
        self.health = health
        self.hostility = hostility
        self.speed = speed
        self.width = 100
        self.height = 100
        self.petLimit = 50
        self.baseHeight = 100
        self.petSpeed = 10
        self.petIndex = 0
        self.petVar = 1
        self.petDown = False
        self.petHasGoneDown = False
        self.petting = False
        self.orcVelocityX = 0
        self.boost = 0
        self.accel = 0
        self.friction = 0.9
        self.startX = ox
        self.startY = oy
        self.oldX = self.ox
        self.nibbleDamage = 100
        self.hasAttacked = False
        self.catForgotThatHeAttacked = True
        self.cooldown = 30
        self.cooldownCounter = 0
        self.kittyDireciton = 'Left'
        self.patSound1 = pygame.mixer.Sound('Sounds/pat1.wav')
        self.patSound2 = pygame.mixer.Sound('Sounds/pat2.wav')
        self.patSound3 = pygame.mixer.Sound('Sounds/pat3.wav')
        self.patSound1.set_volume(0.7)
        self.patSound2.set_volume(0.7)
        self.patSound3.set_volume(0.7)
        self.SoundPlay = 0
        self.image = pygame.image.load('kitty.png').convert_alpha()
        self.imageScaled = pygame.transform.scale(self.image, (self.width, self.height))
        self.flipped = pygame.transform.flip(self.imageScaled, True, False)
        self.orcRect = pygame.Rect(self.ox, self.oy, self.width, self.height)
        self.petRect = pygame.Rect(self.ox, self.oy, self.width + 40, self.height -15)
        self.patImg = pygame.image.load('pat.png').convert_alpha()
        self.patScaled = pygame.transform.scale(self.patImg, (80, 80))
        self.drawImage = self.imageScaled

    def movement(self, player):
        if self.hostility == True:
            self.accel = self.speed * (1 - self.friction)

            if player.x > self.ox:
                self.orcVelocityX += self.accel
            if player.x < self.ox:
                self.orcVelocityX -= self.accel

            self.orcVelocityX *= self.friction

        if self.hostility == False:
            pass

    def smartMove(self, player):

        if self.hostility == True:
            self.accel = self.speed * (1 - self.friction)
            playerCentre = player.x + 35
            bossCentre = self.ox + self.width / 2
            distance = playerCentre - bossCentre

            playerInAir = player.y < 480
            playerAbove = playerInAir and abs(distance) < 140

            if playerAbove == True:
                direction = -1 if distance > 0 else 1

                if self.ox <= 10 and direction == -1:
                    direction = 1
                if self.ox >= 800 - self.width -10 and direction == 1:
                    direction = -1
                self.orcVelocityX += direction * self.accel * 2
            else:
                boost = 1
                if abs(distance) < 250 and playerInAir == False:
                    boost = 1.5
                if distance < -10:
                    self.orcVelocityX -= self.accel * boost
                if distance > 10:
                    self.orcVelocityX += self.accel * boost
            self.orcVelocityX *= self.friction

    def pet(self):
        if not self.petting:
            self.petting = True
            self.petDown = True
            if self.SoundPlay == 0:
                self.patSound1.play()
            if self.SoundPlay == 1:
                self.patSound2.play()
            if self.SoundPlay == 2:
                self.patSound3.play()
            self.SoundPlay += 1
            if self.SoundPlay > 2:
                self.SoundPlay = 0

    def follow(self, following, player):
        if following == True:
            distance = math.sqrt((player.x - self.ox) ** 2 + (player.y - self.oy) ** 2)
            distanceX = player.x - self.ox
            self.accel = self.speed * (1 - self.friction)
            if distance > 100:
                if distanceX > 3:
                    self.orcVelocityX += self.accel + self.boost
                if distanceX < -3:
                    self.orcVelocityX -= self.accel + self.boost

            if distance > 150:
                self.boost = 0.7
            if distance <= 100:
                self.boost = 0

            self.orcVelocityX *= self.friction
            
    def attack(self, player):
        if self.hostility == True:
            if self.hasAttacked == False:
                if self.orcRect.colliderect(player.rect):
                    player.health -= self.nibbleDamage
                    self.hasAttacked = True
                    self.catForgotThatHeAttacked = False
                    #    :)
    def update(self):
        self.oldX = self.ox
        self.ox += self.orcVelocityX
        if self.ox > self.oldX:
            self.kittyDireciton = 'Right'
        if self.ox < self.oldX:
            self.kittyDireciton = 'Left'
        if self.hasAttacked == True:
            self.cooldownCounter += 1
            if self.cooldownCounter > self.cooldown:
                self.cooldownCounter = 0
                self.hasAttacked = False
                self.catForgotThatHeAttacked = True
                #     :)

        if self.petting:
            if self.petDown:
                self.height -= self.petSpeed
                if self.height <= self.petLimit:
                    self.height = self.petLimit
                    self.petDown = False
            else:
                self.height += self.petSpeed
                if self.height >= self.baseHeight:
                    self.height = self.baseHeight
                    self.petting = False


        baseImg = self.flipped if self.kittyDireciton == 'Left' else self.imageScaled
        self.drawImage = pygame.transform.scale(baseImg, (self.width, int(self.height)))

        self.orcRect.topleft = (self.ox, self.oy)
        self.petRect.center = (self.ox + (self.width / 2) + 3, self.oy + (self.height / 2))

    def draw(self, screen):
        drawY = self.oy + (self.baseHeight - self.height)
        screen.blit(self.drawImage, (self.ox, drawY))
        if self.petting:
            patRect = self.patScaled.get_rect(midbottom=(self.ox + self.width / 2, drawY + 15))
            screen.blit(self.patScaled, patRect)
       # pygame.draw.rect(screen, (0, 255, 0), self.petRect, 2)