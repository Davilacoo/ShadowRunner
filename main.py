import os
import pygame
import sys

from settings import *
from assets import Assets
from sound import Sound
from level_loader import load_level_file, build_level
from menu import draw_menu, draw_overlay_message

def draw_text(surf, text, font, color, center, shadow=True):
    img = font.render(text, True, color)
    rect = img.get_rect(center=center)
    if shadow:
        sh = font.render(text, True, (0, 0, 0))
        sh_rect = sh.get_rect(center=(center[0]+2, center[1]+2))
        surf.blit(sh, sh_rect)
    surf.blit(img, rect)

def list_levels():
    folder = "levels"
    files = sorted([f for f in os.listdir(folder) if f.endswith(".txt")])
    return [os.path.join(folder, f) for f in files]

def main():
    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Shadow Runner")
    clock = pygame.time.Clock()

    fonts = (
        pygame.font.Font(None, 86),
        pygame.font.Font(None, 44),
        pygame.font.Font(None, 28),
    )

    tile = min(WIDTH // COLS, HEIGHT // ROWS)
    assets = Assets(tile)
    sound = Sound()

    level_files = list_levels()
    level_index = 0
    attempts = 1

    state = "MENU"
    menu_time = 0.0

    def start_level(i):
        nonlocal player, walls, guards, key_rect, exit_rect
        level_map = load_level_file(level_files[i])
        player, walls, guards, key_rect, exit_rect = build_level(level_map, i, tile, assets, sound)

    player = None
    walls = []
    guards = []
    key_rect = None
    exit_rect = None
    start_level(level_index)

    sound.play_music(sound.menu_music, volume=0.35)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if state == "MENU":
                    if event.key == pygame.K_RETURN:
                        state = "PLAY"
                        sound.play_music(sound.game_music, volume=0.30)
                    if event.key == pygame.K_ESCAPE:
                        running = False

                elif state == "GAME_OVER":
                    if event.key == pygame.K_r:
                        attempts += 1
                        start_level(level_index)
                        state = "PLAY"
                    if event.key == pygame.K_ESCAPE:
                        state = "MENU"
                        sound.play_music(sound.menu_music, volume=0.35)

                elif state == "WIN":
                    if event.key == pygame.K_n:
                        level_index += 1
                        if level_index >= len(level_files):
                            state = "FINISHED"
                        else:
                            attempts = 1
                            start_level(level_index)
                            state = "PLAY"
                    if event.key == pygame.K_ESCAPE:
                        state = "MENU"
                        sound.play_music(sound.menu_music, volume=0.35)

                elif state == "FINISHED":
                    if event.key == pygame.K_r:
                        level_index = 0
                        attempts = 1
                        start_level(level_index)
                        state = "PLAY"
                        sound.play_music(sound.game_music, volume=0.30)
                    if event.key == pygame.K_ESCAPE:
                        state = "MENU"
                        sound.play_music(sound.menu_music, volume=0.35)

        if state == "PLAY":
            player.update(walls)
            for g in guards:
                g.update()

            if key_rect and player.rect.colliderect(pygame.Rect(key_rect)):
                player.has_key = True
                key_rect = None
                if sound.key: sound.key.play()

            if any(g.can_see(player.rect, walls) for g in guards):
                state = "GAME_OVER"
                if sound.spotted: sound.spotted.play()

            if exit_rect and player.rect.colliderect(pygame.Rect(exit_rect)) and player.has_key:
                state = "WIN"
                if sound.win: sound.win.play()

        if state == "MENU":
            menu_time += dt
            draw_menu(screen, fonts, assets, menu_time)
        else:
            screen.fill(BG)
            pygame.draw.rect(screen, FLOOR, (0, 0, COLS*tile, ROWS*tile))

            for w in walls: w.draw(screen)
            for g in guards: g.draw_vision(screen, walls)

            if key_rect:
                screen.blit(assets.key, (key_rect[0], key_rect[1]))
            if exit_rect:
                screen.blit(assets.door, (exit_rect[0], exit_rect[1]))

            for g in guards: g.draw(screen)
            player.draw(screen)

            key_text = "YES" if player.has_key else "NO"
            ui_str = f"Level {level_index+1}/{len(level_files)} | Key: {key_text} | Attempts: {attempts}"
            draw_text(screen, ui_str, fonts[2], UI, (WIDTH//2, 18), shadow=True)

            if state == "GAME_OVER":
                draw_overlay_message(screen, fonts, "YOU WERE SPOTTED!", "R to retry  |  ESC to menu", RED)
            if state == "WIN":
                draw_overlay_message(screen, fonts, "LEVEL CLEARED!", "N next level  |  ESC to menu", ACCENT)
            if state == "FINISHED":
                draw_overlay_message(screen, fonts, "YOU BEAT THE GAME!", "R restart  |  ESC to menu", ACCENT)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
