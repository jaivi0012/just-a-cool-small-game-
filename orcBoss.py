import pygame
import math

class orcBoss:
    def __init__(self, ox, oy, health, height, width):
        self.ox = ox 
        self.oy = oy
        self.health = health # 6000
        self.height = height # 150
        self.width = width # 150
        self.oldX = 0
        self.speed = 2
        self.boost = 0
        self.orcVelocityX = 0
        self.friction = 0.9
        self.orcRect = pygame.Rect(self.ox + 35, self.oy + 25, 80, 100)
        self.boss = pygame.image.load('OrcWalk/Orc1.png').convert_alpha()
        self.scaled = pygame.transform.scale(self.boss, (self.height, self.width))
        self.dra = self.scaled
        self.damage = 6
        self.orcDirection = 'Right'

    # i have no idea how i made this person fight with the playr and get affected by knockback in the past levels
    # this looks so bare bones ill have to add some new functions if i want him to have a fight with the player

    def update(self):
        self.oldX = self.ox
        self.orcRect = pygame.Rect(self.ox + 35, self.oy + 25, 80, 100)
        if self.orcDirection == 'Right':
            self.dra = self.scaled
        if self.orcDirection == 'Left':
            self.dra = pygame.transform.flip(self.scaled, True, False)
        self.ox += self.orcVelocityX

        if self.oldX > self.ox:
            self.orcDirection = 'Left'
        if self.oldX < self.ox:
            self.orcDirection = 'Right'

    def track(self, player, enemy, hostility):
        if hostility == True:
            if player.x > self.ox:
                self.ox += self.speed
                self.orcDirection = 'Right'
            if player.x < self.ox:
                self.ox -= self.speed
                self.orcDirection = 'Left'
        if hostility == False:
            if enemy.ox > self.ox:
                self.ox += self.speed
                self.orcDirection = 'Right'
            if enemy.ox < self.ox:
                self.ox -= self.speed
                self.orcDirection = 'Left'

    def attack(self, player, enemy, hostility):
        if hostility == True:
            if self.orcRect.colliderect(player.playerRect):
                player.health -= self.damage
        if hostility == False:
            if self.orcRect.colliderect(enemy.orcRect):
                enemy.health -= self.damage

    def following(self, player, follow):
        if follow == True:
            distance = math.sqrt((player.x - self.ox) ** 2 + (player.y - self.oy) ** 2)
            distanceX = player.x - self.ox
            self.accel = self.speed * (1 - self.friction)
            if distance > 200:
                if distanceX > 3:
                    self.orcVelocityX += self.accel + self.boost
                if distanceX < -3:
                    self.orcVelocityX -= self.accel + self.boost

            if distance > 250:
                self.boost = 0.6
            if distance <= 200:
                self.boost = 0

            self.orcVelocityX *= self.friction

            # just took this from the cat code and changed a few variables

    def draw(self, screen):
        screen.blit(self.scaled, (self.ox, self.oy))
       # pygame.draw.rect(screen, (0, 255, 0), self.orcRect, 2)