import pygame
import math
from settings import WIDTH, HEIGHT, UI, UI_DIM, ACCENT, BG

def draw_vignette(surface):
    vignette = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for i in range(10):
        alpha = 18 + i*10
        pygame.draw.rect(
            vignette, (0, 0, 0, alpha),
            (i*30, i*20, WIDTH-i*60, HEIGHT-i*40),
            border_radius=40
        )
    surface.blit(vignette, (0, 0))

def draw_text(surf, text, font, color, center, shadow=True):
    img = font.render(text, True, color)
    rect = img.get_rect(center=center)
    if shadow:
        sh = font.render(text, True, (0, 0, 0))
        sh_rect = sh.get_rect(center=(center[0]+2, center[1]+2))
        surf.blit(sh, sh_rect)
    surf.blit(img, rect)

def draw_menu(screen, fonts, assets, menu_time):
    font_big, font_mid, font_small = fonts

    if assets.menu_bg:
        screen.blit(assets.menu_bg, (0, 0))
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))
    else:
        screen.fill(BG)

    draw_vignette(screen)

    draw_text(screen, "SHADOW RUNNER", font_big, (0,0,0),
              (WIDTH//2+3, HEIGHT//2-157), shadow=False)
    draw_text(screen, "SHADOW RUNNER", font_big, (25,25,35),
              (WIDTH//2+1, HEIGHT//2-155), shadow=False)
    draw_text(screen, "SHADOW RUNNER", font_big, UI,
              (WIDTH//2, HEIGHT//2-150), shadow=False)

    draw_text(screen, "Stealth your way to the exit.", font_small, UI_DIM,
              (WIDTH//2, HEIGHT//2 - 70), shadow=False)
    draw_text(screen, "Collect the key. Avoid the guards' lights.", font_small, UI_DIM,
              (WIDTH//2, HEIGHT//2 - 40), shadow=False)

    pulse = 0.6 + 0.4 * math.sin(menu_time * 3)
    enter_color = (
        int(ACCENT[0]*pulse + 255*(1-pulse)),
        int(ACCENT[1]*pulse + 255*(1-pulse)),
        int(ACCENT[2]*pulse + 255*(1-pulse))
    )
    draw_text(screen, "ENTER to start", font_mid, enter_color,
              (WIDTH//2, HEIGHT//2 + 30), shadow=True)
    draw_text(screen, "ESC to quit", font_small, UI_DIM,
              (WIDTH//2, HEIGHT//2 + 85), shadow=False)
    draw_text(screen, "WASD / Arrows to move", font_small, UI_DIM,
              (WIDTH//2, HEIGHT - 40), shadow=False)

def draw_overlay_message(screen, fonts, title, subtitle, title_color):
    font_big, font_mid, _ = fonts
    draw_text(screen, title, font_big, title_color, (WIDTH//2, HEIGHT//2 - 30))
    draw_text(screen, subtitle, font_mid, UI, (WIDTH//2, HEIGHT//2 + 50))
