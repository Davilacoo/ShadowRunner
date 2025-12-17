import math
import pygame
from settings import GUARD_BASE_SPEED, GUARD_BASE_RANGE_TILES, GUARD_RANGE_GROW_TILES, GUARD_BASE_FOV_DEG, GUARD_FOV_GROW_TILES
from vision import draw_vision

class Guard:
    def __init__(self, pos, image, waypoints, tile, difficulty=1.0):
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)
        self.waypoints = waypoints
        self.target_i = 0

        self.speed = GUARD_BASE_SPEED * difficulty
        self.vx, self.vy = 1.0, 0.0

        self.range = int(tile * (GUARD_BASE_RANGE_TILES + GUARD_RANGE_GROW_TILES * difficulty))
        self.fov = math.radians(GUARD_BASE_FOV_DEG + GUARD_FOV_GROW_TILES * difficulty)

    def update(self):
        if not self.waypoints:
            return
        tx, ty = self.waypoints[self.target_i]
        cx, cy = self.rect.center
        dx, dy = tx - cx, ty - cy
        dist = math.hypot(dx, dy)
        if dist < 3:
            self.target_i = (self.target_i + 1) % len(self.waypoints)
            return
        nx, ny = dx/dist, dy/dist
        self.vx, self.vy = nx, ny
        self.rect.x += nx * self.speed
        self.rect.y += ny * self.speed

    def can_see(self, player_rect, walls):
        ox, oy = self.rect.center
        px, py = player_rect.center
        dx, dy = px - ox, py - oy
        dist = math.hypot(dx, dy)
        if dist > self.range:
            return False

        dir_ang = math.atan2(self.vy, self.vx)
        tar_ang = math.atan2(dy, dx)
        diff = (tar_ang - dir_ang + math.pi) % (2*math.pi) - math.pi
        if abs(diff) > self.fov / 2:
            return False

        steps = int(dist/6) + 1
        for i in range(1, steps + 1):
            t = i / steps
            x = ox + dx * t
            y = oy + dy * t
            p = pygame.Rect(x-2, y-2, 4, 4)
            for w in walls:
                if p.colliderect(w.rect):
                    return False
        return True

    def draw(self, surf):
        surf.blit(self.image, self.rect)

    def draw_vision(self, surf, walls):
        ox, oy = self.rect.center
        dir_ang = math.atan2(self.vy, self.vx)
        draw_vision(surf, (ox, oy), dir_ang, self.fov, walls, self.range)
