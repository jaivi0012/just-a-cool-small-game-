import pygame
import random
import math


class Wolf:
    _img_cache = None        
    def __init__(self, x, y, health1, health2, speed):
        self.x = x
        self.y = y
        self.oldX = 0
        self.health = random.randint(health1, health2)
        self.speed = random.uniform(speed - 1.0, speed + 1.5)
        self.velocityX = 0
        self.friction = 0.9
        self.accel = 0
        self.attackTimer = random.randint(8, 20)
        self.attackDamage = random.randint(17, 40)
        self.attackCounter = 0
        self.target = None
        self.attackRedy = True

        if Wolf._img_cache is None:
            img = pygame.image.load('wolf.png').convert_alpha()
            scaled = pygame.transform.scale(img, (60, 60))
            Wolf._img_cache = (scaled, pygame.transform.flip(scaled, True, False))
        self.scaled, self.flipped = Wolf._img_cache

        self.rect = pygame.Rect(self.x + 10, self.y + 10, 40, 50) 
        self.drawImg = self.scaled
        self.dir = 'Left'

        self.standOff = random.randint(8, 45)
        self.side = random.choice([-1, 1])
        self.idleFrames = 0

    def _validTarget(self, orc):

        return orc.health > 0 and -50 <= orc.ox <= 800

    def _steerTo(self, goalX):
        """Accelerate toward goalX, but coast (no thrust) once inside the dead-zone.
        The old code thrusted every frame, so wolves overshot and vibrated forever.
        This is Not the Most Accurate version So i May change it Later it doesnt Work like
        I want it to even Tho i have Changed it once when working ill Chnge it later"""
        self.accel = self.speed * (1 - self.friction)
        dx = goalX - self.x
        if abs(dx) > 6:
            self.velocityX += self.accel if dx > 0 else -self.accel
        else:
            self.velocityX *= 0.5     
        self.velocityX *= self.friction
        self.x += self.velocityX

    def update(self, orcList, player):
        if self.health <= 0:
            return
        self.oldX = self.x

        if (self.target is None or self.target.health <= 0
                or self.target not in orcList or not self._validTarget(self.target)):
            self.target = None
            bestDistance = float('inf')
            for orc in orcList:
                if not self._validTarget(orc):
                    continue
                distance = math.hypot(orc.ox - self.x, orc.oy - self.y)
                if distance < bestDistance:
                    bestDistance = distance
                    self.target = orc

        if self.target is None:
    
            self._steerTo(player.x + 35 + self.side * (self.standOff + 30))
            self.idleFrames += 1
            if self.idleFrames > 180:
                self.health = 0
        else:
            self.idleFrames = 0
            centre = self.target.ox + 35
            self._steerTo(centre + self.side * self.standOff)

        self.x = max(0, min(740, self.x))
        self.rect.topleft = (self.x + 10, self.y + 10)

       
        if self.velocityX < -0.3:
            self.dir = 'Left'
        elif self.velocityX > 0.3:
            self.dir = 'Right'

        if self.target is not None:
            if self.attackRedy == False:
                self.attackCounter += 1
                if self.attackCounter >= self.attackTimer:
                    self.attackCounter = 0
                    self.attackRedy = True
            if self.attackRedy == True:
                if self.rect.colliderect(self.target.orcRect):
                    self.attackRedy = False
                    self.target.health -= self.attackDamage

        self.drawImg = self.scaled if self.dir == 'Left' else self.flipped

    def Draw(self, screen):
        screen.blit(self.drawImg, (self.x, self.y))