import pygame
import math

class System:
    def __init__(self, x, y, player):
        self.x = x
        self.y = y
        self.oldX = x
        self.oldY = y
        self.direction = 'Left'
        self.floatingUp = False
        self.Hovering = True
        self.Decending = False
        self.player = player
        self.velocityX = 0
        self.velocityY = 0
        self.speed = 10
        self.accelX = 0
        self.accelY = 0
        self.resistance = 0.9
        self.width = 25
        self.height = 25
        self.Rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self, targetx, targety):
        distance = math.sqrt((self.player.x - self.x) ** 2 + (self.player.y - self.y) ** 2)
        self.accelX = self.speed * (1 - self.resistance)
        self.accelY = self.speed * (1 - self.resistance)
        
        if distance > 10:
            if targetx > self.x:
                self.velocityX += self.accelX
            if targetx < self.x:
                self.velocityX -= self.accelX

            if targety > self.y:
                self.velocityY += self.accelY
            if targety < self.y:
                self.velocityY -= self.accelY

            self.velocityY *= self.resistance
            self.velocityX *= self.resistance

    def follow(self):
        distance = math.sqrt((self.player.x - self.x) ** 2 + (self.player.y - self.y) ** 2)
        distanceY = self.player.y - self.y
        distanceX = self.player.x - self.x
        self.accelX = self.speed * (1 - self.resistance)
        self.accelY = self.speed * (1 - self.resistance)
        if distance > 50: 
            if distanceY > 3:
                self.velocityY += self.accelY
            elif distanceY < -3:
                self.velocityY -= self.accelY
        if distance > 100: 
            if distanceX > 45:
                self.velocityX += self.accelX
            elif distanceX < -45:
                self.velocityX -= self.accelX

        if self.Decending == True and self.y > self.player.y and self.velocityY != 0:
            self.velocityY = 0

        self.velocityY *= self.resistance
        self.velocityX *= self.resistance

    
    def update(self):
        self.oldX = self.x
        self.oldY = self.y

        self.x += self.velocityX
        self.y += self.velocityY
        self.Rect = pygame.Rect(self.x, self.y, self.width, self.height)

        if self.x > self.oldX:
            self.direction = 'Right'
        if self.x < self.oldX:
            self.direction = 'Left'
        if self.y > self.oldY:
            self.Decending = True
            self.Hovering = False
            self.floatingUp = False
        if self.y < self.oldY:
            self.Decending = False
            self.Hovering = False
            self.floatingUp = True
        if self.y == self.oldY:
            self.Decending = False
            self.Hovering = True
            self.floatingUp = False

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), self.Rect, 2)