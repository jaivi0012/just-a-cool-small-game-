import pygame
import math

class orcBoss:
    def __init__(self, ox, oy, health, height, width):
        self.ox = ox 
        self.oy = oy
        self.health = health # 6000
        self.height = height # 150
        self.width = width # 150
        self.move = False
        self.targetReached = False
        self.targetFound = False
        self.targetDistances = []
        self.targets = []
        self.target = None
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

    def goTo(self, targetX, targetY, moving):
        self.accel = self.speed * (1 - self.friction)
        distance = math.sqrt((targetX - self.ox) ** 2 + (targetY - self.oy) ** 2)
        if moving == True:
            if distance > 20:
                self.move = True
            if distance < 20:
                self.move = False
                self.targetReached = True

            if self.move == True:
                if targetX > self.ox:
                    self.orcVelocityX += self.accel
                if targetX < self.ox:
                    self.orcVelocityX -= self.accel + 2
            

            self.orcVelocityX *= self.friction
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

    def _validTarget(self, enemy):
            return enemy is not self and enemy.health > 0 and -50 <= enemy.ox <= 800
            ''' took this from the wolf code with minor changes here and there'''
    def massacre(self, orc_List):
        if (self.target is None or self.target.health <= 0
                or self.target not in orc_List or not self._validTarget(self.target)):
            self.target = None
            bestDistance = float('inf')
            for enemy in orc_List:
                if not self._validTarget(enemy):
                    continue
                distance = math.hypot(enemy.ox - self.ox, enemy.oy - self.oy)
                if distance < bestDistance:
                    bestDistance = distance
                    self.target = enemy

        if self.target is not None:
            self.accel = self.speed * (1 - self.friction)
            dx = self.target.ox - self.ox
            if abs(dx) > 10:
                self.orcVelocityX += self.accel if dx > 0 else -self.accel
            else:
                self.orcVelocityX *= 0.5
            self.orcVelocityX *= self.friction

            if self.orcRect.colliderect(self.target.orcRect):
                self.target.health -= self.damage
        else:
            self.orcVelocityX *= 0.5
                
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
        screen.blit(self.dra, (self.ox, self.oy))
       # pygame.draw.rect(screen, (0, 255, 0), self.orcRect, 2)