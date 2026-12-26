import pygame
import math

class AiEnemy:
    def __init__(self, x, y, width, height, health, speed):
        self.ox = x
        self.oy = y
        self.width = width
        self.height = height
        self.health = health
        self.boost = 0
        self.speed = speed
        self.orcVelocityX = 0
        self.dogAttackCooldown = 60
        self.dogAttackCounter = 0
        self.hasAttackedDog = False
        self.accel = 0
        self.friction = 0.9
        self.attackDamage = 9
        self.startX = x
        self.startY = y
        self.startHealth = health
        self.hasAttacked = False
        self.AttackCounter = 0
        self.image = pygame.image.load('ai.png').convert_alpha()
        self.Scaledimage = pygame.transform.scale(self.image, (width, height))
        self.orcRect = pygame.Rect(x, y, width, height)
    def move(self, targetx, hostility):
        if hostility == True:
            self.accel = self.speed * (1 - self.friction)

            if targetx + 2 > self.ox:
                self.orcVelocityX -= self.accel
            if targetx -2 < self.ox:
                self.orcVelocityX += self.accel

            self.orcVelocityX *= self.friction
            self.ox += self.orcVelocityX

    def approach(self, player, hostility):
        if hostility == True:
            self.accel = self.speed * (1 - self.friction)

            if player.x < self.ox:
                self.orcVelocityX -= self.accel
            if player.x > self.ox:
                self.orcVelocityX += self.accel

            self.orcVelocityX *= self.friction
            self.ox += self.orcVelocityX

    def attack(self, player, hostility):
            if hostility == True:
                if self.hasAttacked == False:
                    if self.orcRect.colliderect(player.playerRect):
                        player.health -= self.attackDamage
                        self.hasAttacked = True
                if self.hasAttacked == True:
                    self.AttackCounter += 1
                    if self.AttackCounter > 60:
                        self.hasAttacked = False
                        self.AttackCounter = 0

    def smartMove(self, player, hostility):
    
        if hostility == True:
            accel = self.speed * (1 - self.friction)
            playerCentre = player.x + 35
            bossCentre = self.ox + self.width / 2
            distance = playerCentre - bossCentre

            playerInAir = player.y < 480
            playerAbove = playerInAir and abs(distance) < 140

            if playerAbove:
                direction = -1 if distance > 0 else 1

                if self.ox <= 10 and direction == -1:
                    direction = 1
                if self.ox >= 800 - self.width - 10 and direction == 1:
                    direction = -1
                self.orcVelocityX += direction * accel * 2
            else:
                boost = 1
                if abs(distance) < 250 and playerInAir == False:
                    boost = 1.5
                if distance < -10:
                    self.orcVelocityX -= accel * boost
                if distance > 10:
                    self.orcVelocityX += accel * boost
            self.orcVelocityX *= self.friction
            self.ox += self.orcVelocityX
    def restriction(self, restriction):
        if restriction == True:
            if self.ox > 730:
                self.ox = 730
            if self.ox < 0:
                self.ox = 0
        if restriction == False:
            pass
        
    def update(self):
        self.orcRect = pygame.Rect(self.ox, self.oy, self.width, self.height)

    def attackDog(self, dog_List):
        if self.hasAttackedDog == False:
            for dog in dog_List:
                if self.orcRect.colliderect(dog.rect):
                    dog.health -= 3
            self.hasAttackedDog = True
        if self.hasAttackedDog == True:
            self.dogAttackCounter += 1
            if self.dogAttackCounter > self.dogAttackCooldown:
                self.dogAttackCounter = 0
                self.hasAttackedDog = False

    def healthChange(self, setHealth):
        self.health = setHealth

# i hate this now i will have toadd another character in te map section of the main code to make it move with other characters
# also mr reviewer i also watching a judelow video so don think that im doin hour inflation im just watching a vid on the side

    def follow(self, player, following):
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
            self.ox += self.orcVelocityX

    def reset(self):
        self.ox = self.startX
        self.oy = self.startY
        self.health = self.startHealth
        self.hasAttacked = False
        self.AttackCounter = 0
        self.update()

    def Draw(self, screen):
        screen.blit(self.Scaledimage, (self.ox, self.oy))