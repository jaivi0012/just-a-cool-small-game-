import pygame
import math
import random

class System:
    def __init__(self, x, y, player):
        self.x = x
        self.y = y
        self.oldX = x
        self.oldY = y
        self.direction = 'Left'
        self.floatingUp = False
        self.appearing = False
        self.appearTimer = 0
        self.appearParticles = []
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
        self.image = pygame.image.load('followerSystem.png').convert_alpha()

    def startAppear(self):
        self.appearing = True
        self.appearTimer = 0
        self.appearParticles = []
        
    def move(self, targetx, targety, following):
        if following == False:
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

        if following == True:
            pass

    def follow(self, following):
        if following == True:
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
        if following == False:
            pass
    
    def update(self):
        if self.appearing:
            self.appearTimer += 1
            cx = self.x + self.image.get_width() / 2
            cy = self.y + self.image.get_height() / 2

            if self.appearTimer <= 45:
                for _ in range(3):
                    angle = (self.appearTimer * 0.25) + random.uniform(0, math.tau)
                    dist = random.uniform(90, 160)
                    self.appearParticles.append({
                        'x': cx + math.cos(angle) * dist,
                        'y': cy + math.sin(angle) * dist,
                        'vx': -math.cos(angle) * 4.5,
                        'vy': -math.sin(angle) * 4.5,
                        'life': 25,
                        'color': random.choice([(0, 255, 255), (255, 255, 255), (120, 200, 255)])
                    })

            if self.appearTimer == 46:
                for i in range(32):
                    angle = (i / 32) * math.tau + random.uniform(-0.1, 0.1)
                    spd = random.uniform(4, 11)
                    self.appearParticles.append({
                        'x': cx,
                        'y': cy,
                        'vx': math.cos(angle) * spd,
                        'vy': math.sin(angle) * spd,
                        'life': 35,
                        'color': random.choice([(0, 255, 255), (255, 255, 180), (255, 255, 255)])
                    })

            # Update particles
            for p in self.appearParticles[:]:
                p['x'] += p['vx']
                p['y'] += p['vy']
                p['vx'] *= 0.94
                p['vy'] *= 0.94
                p['life'] -= 1
                if p['life'] <= 0:
                    self.appearParticles.remove(p)

            # Finish animation after 90 frames (~1.5 sec)
            if self.appearTimer >= 90:
                self.appearing = False
            return
        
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
        if not self.appearing:
            screen.blit(self.image, (self.x, self.y))
            return

        t = self.appearTimer
        cx = self.x + self.image.get_width() / 2
        cy = self.y + self.image.get_height() / 2

        if t <= 50:
            p = min(1.0, t / 45)
            beamW = int(8 + 46 * p)
            beamAlpha = int(160 * (1 - max(0, (t - 40) / 10)))
            beamSurf = pygame.Surface((beamW, int(cy) + 20), pygame.SRCALPHA)
            beamSurf.fill((100, 240, 255, beamAlpha))
            screen.blit(beamSurf, (cx - beamW // 2, 0))

            for idx, spinDir in enumerate((1, -1)):
                radius = max(12, (110 - idx * 25) * (1 - p * 0.75))
                rot = t * 0.12 * spinDir
                pts = [
                    (cx + math.cos(rot + k * math.pi / 2) * radius,
                     cy + math.sin(rot + k * math.pi / 2) * radius)
                    for k in range(4)
                ]
                pygame.draw.polygon(screen, (0, 255, 255), pts, 2)
        if t >= 45:
            p2 = (t - 45) / 45
            shockR = int(15 + p2 * 220)
            shockAlpha = max(0, int(255 * (1 - p2)))
            shockSurf = pygame.Surface((shockR * 2 + 4, shockR * 2 + 4), pygame.SRCALPHA)
            pygame.draw.circle(shockSurf, (150, 255, 255, shockAlpha), (shockR + 2, shockR + 2), shockR, 4)
            screen.blit(shockSurf, (cx - shockR - 2, cy - shockR - 2))

            if t < 60:
                scale = 0.2 + 1.4 * ((t - 45) / 15)
            else:
                scale = 1.6 - 0.6 * ((t - 60) / 30)

            w = max(1, int(self.image.get_width() * scale))
            h = max(1, int(self.image.get_height() * scale))
            popped = pygame.transform.scale(self.image, (w, h))
            screen.blit(popped, (cx - w / 2, cy - h / 2))

        for p in self.appearParticles:
            size = max(2, int(p['life'] / 6))
            pygame.draw.circle(screen, p['color'], (int(p['x']), int(p['y'])), size)