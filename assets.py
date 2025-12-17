import os
import pygame
from settings import ASSETS_DIR, WIDTH, HEIGHT

def remove_light_bg(img, lum_thresh=205, sat_thresh=25):
    img = img.convert_alpha()
    w, h = img.get_size()
    for x in range(w):
        for y in range(h):
            r, g, b, a = img.get_at((x, y))
            lum = (r + g + b) / 3
            sat = max(r, g, b) - min(r, g, b)
            if lum >= lum_thresh and sat <= sat_thresh:
                img.set_at((x, y), (0, 0, 0, 0))
    return img

def load_base(path):
    return remove_light_bg(pygame.image.load(path).convert_alpha())

class Assets:
    def __init__(self, tile):
        self.tile = tile
        self.base_player = load_base(os.path.join(ASSETS_DIR, "player.png"))
        self.base_guard  = load_base(os.path.join(ASSETS_DIR, "guard.png"))
        self.base_key    = load_base(os.path.join(ASSETS_DIR, "key.png"))
        self.base_door   = load_base(os.path.join(ASSETS_DIR, "door.png"))
        self.base_wall   = load_base(os.path.join(ASSETS_DIR, "wall.png"))

        self.menu_bg = None
        menu_path = os.path.join(ASSETS_DIR, "menu_bg.png")
        if os.path.exists(menu_path):
            self.menu_bg = pygame.image.load(menu_path).convert()
            self.menu_bg = pygame.transform.smoothscale(self.menu_bg, (WIDTH, HEIGHT))

        self.rescale(tile)

    def rescale(self, tile):
        self.tile = tile
        ps = int(tile * 0.65)
        gs = int(tile * 0.65)
        ks = int(tile * 0.5)
        ds = int(tile * 0.85)

        self.player = pygame.transform.smoothscale(self.base_player, (ps, ps))
        self.guard  = pygame.transform.smoothscale(self.base_guard,  (gs, gs))
        self.key    = pygame.transform.smoothscale(self.base_key,    (ks, ks))
        self.door   = pygame.transform.smoothscale(self.base_door,   (ds, ds))
        self.wall   = pygame.transform.smoothscale(self.base_wall,   (tile, tile))
