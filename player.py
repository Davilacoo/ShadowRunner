import pygame
from settings import PLAYER_SPEED

class Player:
    def __init__(self, pos, image, sound=None):
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)
        self.speed = PLAYER_SPEED
        self.has_key = False
        self.step_timer = 0

    def update(self, walls):
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
        dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])
        moving = (dx != 0 or dy != 0)

        self.rect.x += dx * self.speed
        for w in walls:
            if self.rect.colliderect(w.rect):
                if dx > 0: self.rect.right = w.rect.left
                if dx < 0: self.rect.left = w.rect.right

        self.rect.y += dy * self.speed
        for w in walls:
            if self.rect.colliderect(w.rect):
                if dy > 0: self.rect.bottom = w.rect.top
                if dy < 0: self.rect.top = w.rect.bottom


    def draw(self, surf):
        surf.blit(self.image, self.rect)
