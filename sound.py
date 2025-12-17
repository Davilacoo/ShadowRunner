import os
import pygame
from settings import SFX_DIR, MUSIC_DIR

def safe_load_sound(filename):
    path = os.path.join(SFX_DIR, filename)
    if os.path.exists(path):
        return pygame.mixer.Sound(path)
    return None

class Sound:
    def __init__(self):
        self.key     = safe_load_sound("key.mp3")
        self.spotted = safe_load_sound("spotted.mp3")
        self.win     = safe_load_sound("win.mp3")

        self.menu_music = os.path.join(MUSIC_DIR, "menu.mp3")
        self.game_music = os.path.join(MUSIC_DIR, "game.mp3")
        self.current_music = None

    def play_music(self, path, volume=0.35):
        if not os.path.exists(path):
            return
        if self.current_music == path:
            return
        self.current_music = path
        pygame.mixer.music.stop()
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)
