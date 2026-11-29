import pygame
import math
import random
class teleport:
    def __init__(self, x, y,):
        self.x = x
        self.y = y
        self.reached = False
        self.liftforce = 5
        self.width = 50
        self.height = 50
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

        self._anim_time = 0.0
        self._collapse_time = 0.0
        self._collapse_duration = 1.6
        self._prev_reached = False
        self._rng = random.Random(7)
        self.fading_out = False
        self.animation_done = False
        self._fade_active = False
        self._fade_time = 0.0
        self._fade_in_duration = 0.25 
        self._fade_out_duration = 0.45  
        self._prev_reached_for_fade = False
        self._sparks = [
            {
                "angle": self._rng.uniform(0, math.tau),
                "radius": self._rng.uniform(16, 52),
                "speed": self._rng.uniform(1.8, 3.8),
                "size": self._rng.uniform(2, 4),
            }
            for _ in range(24)
        ]

        self._void_shards = [
            {
                "angle": self._rng.uniform(0, math.tau),
                "dist": self._rng.uniform(50, 340),
                "spin": self._rng.uniform(3.0, 7.0) * self._rng.choice([-1, 1]),
                "pull": self._rng.uniform(170, 360),
                "length": self._rng.uniform(4, 10),
                "color": self._rng.choice([
                    (190, 85, 255, 230),
                    (60, 225, 255, 230),
                    (245, 200, 255, 240),
                ]),
            }
            for _ in range(80)
        ]

        self._blades = [
            {
                "angle": (math.tau / 10) * i + self._rng.uniform(-0.1, 0.1),
                "reach_mult": self._rng.uniform(0.65, 1.2),
                "width": self._rng.uniform(3, 7),
            }
            for i in range(10)
        ]

    def update(self):
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def liftplayer(self, player):
       # if self.reached == False:
        if self.x > player.x:
            player.x += self.liftforce
        if self.x < player.x:
            player.x -= self.liftforce
        if self.y > player.y:
            player.y += self.liftforce
        if self.y < player.y:
            player.y -= self.liftforce

        distance = math.hypot(self.x - player.x, self.y - player.y)

        if self.reached == False:
            player.y_velocity = 0

        if distance < 20:
            self.reached = True

        if self.reached == True:
            player.y = self.y

    def animation(self, surface, dt=1 / 60):
        dt = max(0.0, min(dt, 0.05))
        self._anim_time += dt

        if self.reached and not self._prev_reached:
            self._collapse_time = 0.0
        elif not self.reached:
            self._collapse_time = 0.0
        self._prev_reached = self.reached

        w, h = surface.get_size()
        cx, cy = int(self.x + self.width / 2), int(self.y + self.height / 2)
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)

        if not self.reached:
            pulse = 0.5 + 0.5 * math.sin(self._anim_time * 8.0)
            core_r = int(20 + pulse * 7)

            pygame.draw.circle(overlay, (125, 45, 255, 110), (cx, cy), core_r + 22, 2)
            pygame.draw.circle(overlay, (40, 225, 255, 185), (cx, cy), core_r + 6, 3)
            pygame.draw.circle(overlay, (12, 3, 24, 235), (cx, cy), int(core_r * 0.6))
            pygame.draw.circle(overlay, (240, 220, 255, 230), (cx, cy), int(core_r * 0.25))

            for i in range(4):
                direction = 1 if i % 2 == 0 else -1
                start = self._anim_time * (2.6 + i * 0.55) * direction + i * (math.tau / 4)
                rad = 32 + i * 6
                arc_rect = pygame.Rect(cx - rad, cy - rad, rad * 2, rad * 2)
                pygame.draw.arc(overlay, (205, 110, 255, 220), arc_rect, start, start + 1.25, 3)

            for sp in self._sparks:
                ang = sp["angle"] + self._anim_time * sp["speed"]
                rad = sp["radius"] + math.sin(self._anim_time * 6.0 + sp["angle"]) * 6
                sx = cx + int(math.cos(ang) * rad)
                sy = cy + int(math.sin(ang) * rad)
                pygame.draw.circle(overlay, (145, 248, 255, 225), (sx, sy), int(sp["size"]))

            if int(self._anim_time * 18) % 3 == 0:
                a1 = self._anim_time * 5.0
                mid_x = cx + int(math.cos(a1 + 0.3) * 28)
                mid_y = cy + int(math.sin(a1 + 0.3) * 28)
                end_x = cx + int(math.cos(a1 + 0.7) * 52)
                end_y = cy + int(math.sin(a1 + 0.7) * 52)
                pygame.draw.lines(overlay, (180, 250, 255, 210), False, [(cx, cy), (mid_x, mid_y), (end_x, end_y)], 2)

            surface.blit(overlay, (0, 0))
            return

        self._collapse_time += dt
        p = min(1.0, self._collapse_time / self._collapse_duration)

        tear = min(1.0, p / 0.32)
        swallow = max(0.0, min(1.0, (p - 0.12) / 0.72))
        snap = max(0.0, (p - 0.80) / 0.20)
        max_len = math.hypot(w, h) * 0.75

        shake_amp = (1.0 - snap * 0.7) * (4.0 + swallow * 14.0)
        shake_x = int(math.sin(self._anim_time * 67.0) * shake_amp)
        shake_y = int(math.cos(self._anim_time * 83.0) * shake_amp)
        scx, scy = cx + shake_x, cy + shake_y

        for idx, blade in enumerate(self._blades):
            length = max_len * tear * blade["reach_mult"] * (1.0 - 0.25 * snap)
            ang = blade["angle"] + math.sin(self._anim_time * 4.5 + blade["angle"]) * 0.06
            perp = ang + math.pi / 2
            hw = blade["width"] * (1.2 + tear * 2.6)

            tip_x = scx + math.cos(ang) * length
            tip_y = scy + math.sin(ang) * length
            pts = [
                (scx + math.cos(perp) * hw, scy + math.sin(perp) * hw),
                (tip_x, tip_y),
                (scx - math.cos(perp) * hw, scy - math.sin(perp) * hw),
            ]
            pygame.draw.polygon(overlay, (145, 35, 255, int(175 * (1.0 - snap * 0.4))), pts)
            pygame.draw.line(overlay, (235, 252, 255, 240), (scx, scy), (tip_x, tip_y), 2)

            if idx % 2 == 0 and tear > 0.15:
                seg1_x = scx + math.cos(ang) * (length * 0.35) + math.cos(perp) * 14
                seg1_y = scy + math.sin(ang) * (length * 0.35) + math.sin(perp) * 14
                seg2_x = scx + math.cos(ang) * (length * 0.7) - math.cos(perp) * 12
                seg2_y = scy + math.sin(ang) * (length * 0.7) - math.sin(perp) * 12
                pygame.draw.lines(
                    overlay,
                    (120, 245, 255, 220),
                    False,
                    [(scx, scy), (seg1_x, seg1_y), (seg2_x, seg2_y), (tip_x, tip_y)],
                    2,
                )

        for ring_i in range(3):
            ring_p = (p * 1.6 + ring_i * 0.33) % 1.0
            ring_r = int(20 + ring_p * max(w, h) * 0.45)
            ring_alpha = int(190 * (1.0 - ring_p))
            if ring_alpha > 5:
                pygame.draw.circle(overlay, (185, 95, 255, ring_alpha), (scx, scy), ring_r, 3)

        for shard in self._void_shards:
            mult = 1.0 + swallow * 4.2
            shard["angle"] += shard["spin"] * dt * mult
            shard["dist"] -= shard["pull"] * dt * mult

            if shard["dist"] < 12:
                if p < 0.85:
                    shard["angle"] = self._rng.uniform(0, math.tau)
                    shard["dist"] = self._rng.uniform(160, 460)
                else:
                    continue

            stretch = max(1.0, (190.0 / max(15.0, shard["dist"])) * 1.6)
            x1 = scx + math.cos(shard["angle"]) * shard["dist"]
            y1 = scy + math.sin(shard["angle"]) * shard["dist"]
            tang = shard["angle"] + (math.pi / 2 if shard["spin"] >= 0 else -math.pi / 2)
            x2 = x1 + math.cos(tang) * shard["length"] * stretch
            y2 = y1 + math.sin(tang) * shard["length"] * stretch

            pygame.draw.line(overlay, shard["color"], (x1, y1), (x2, y2), 3)

        horizon_r = int((24 + swallow * 96) * (1.0 - 0.65 * snap))
        accretion_r = int(horizon_r * 1.45)

        if accretion_r > 6:
            disk_w = accretion_r * 2 + 24
            disk_h = max(12, int(accretion_r * 0.65))
            disk_surf = pygame.Surface((disk_w, disk_h), pygame.SRCALPHA)
            pygame.draw.ellipse(disk_surf, (165, 55, 255, 165), (0, 0, disk_w, disk_h), 6)
            pygame.draw.ellipse(disk_surf, (80, 235, 255, 220), (8, 4, max(4, disk_w - 16), max(4, disk_h - 8)), 3)
            tilted = pygame.transform.rotate(disk_surf, -24.0 + math.sin(self._anim_time * 3.0) * 6.0)
            overlay.blit(tilted, (scx - tilted.get_width() // 2, scy - tilted.get_height() // 2))

        if horizon_r > 2:
            pygame.draw.circle(overlay, (3, 1, 8, 254), (scx, scy), horizon_r)
            pygame.draw.circle(overlay, (235, 145, 255, 245), (scx, scy), horizon_r, 3)
            pygame.draw.circle(overlay, (250, 240, 255, 230), (scx, scy), max(2, horizon_r // 6))


        if snap > 0.0:
            flash_a = int(245 * math.sin(min(1.0, snap) * math.pi))
            flash_r = int(24 + snap * 240)
            pygame.draw.circle(overlay, (245, 235, 255, flash_a), (scx, scy), flash_r)

        surface.blit(overlay, (0, 0))

    def fade_out(self, surface, dt=1 / 60):
        dt = max(0.0, min(dt, 0.05))

        if self.reached and not self._prev_reached_for_fade:
            self._fade_active = True
            self._fade_time = 0.0
            self.fading_out = False
            self.animation_done = False
        elif not self.reached:
            self._fade_active = False
            self._fade_time = 0.0
            self.fading_out = False
            self.animation_done = False

        self._prev_reached_for_fade = self.reached

        if not self._fade_active:
            return

        self._fade_time += dt
        total_duration = self._fade_in_duration + self._fade_out_duration

        if self._fade_time <= self._fade_in_duration:
            self.fading_out = False
            t = self._fade_time / max(0.001, self._fade_in_duration)
            alpha = int(255 * t)
        elif self._fade_time < total_duration:
            self.fading_out = True
            t = (self._fade_time - self._fade_in_duration) / max(0.001, self._fade_out_duration)
            alpha = int(255 * (1.0 - t))
        else:
            alpha = 0
            self.fading_out = False
            self.animation_done = True
            self._fade_active = False

        if alpha > 0:
            white_overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
            white_overlay.fill((255, 255, 255, max(0, min(255, alpha))))
            surface.blit(white_overlay, (0, 0))