import math
import pygame
from settings import YELLOW_CONE, YELLOW_CORE, WIDTH, HEIGHT

def ray_to_wall(origin, angle, walls, rng, step=6):
    ox, oy = origin
    dx, dy = math.cos(angle), math.sin(angle)
    for d in range(0, rng, step):
        x = ox + dx * d
        y = oy + dy * d
        p = pygame.Rect(x-2, y-2, 4, 4)
        for w in walls:
            if p.colliderect(w.rect):
                return (x, y)
    return (ox + dx*rng, oy + dy*rng)

def cone_polygon(origin, direction_angle, fov, walls, rng, rays=30):
    half = fov / 2
    points = [origin]
    for i in range(rays+1):
        a = direction_angle - half + (fov * i / rays)
        points.append(ray_to_wall(origin, a, walls, rng))
    return points

def draw_vision(surface, origin, direction_angle, fov, walls, rng):
    cone = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    outer = cone_polygon(origin, direction_angle, fov, walls, rng, rays=30)
    pygame.draw.polygon(cone, YELLOW_CONE, outer)
    core_fov = fov * 0.55
    core = cone_polygon(origin, direction_angle, core_fov, walls, rng, rays=12)
    pygame.draw.polygon(cone, YELLOW_CORE, core)
    surface.blit(cone, (0, 0))
