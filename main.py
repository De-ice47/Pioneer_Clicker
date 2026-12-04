import os
import math
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
screen = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Pioneer Clicker")
font = pygame.font.Font(None, 48)
clock = pygame.time.Clock()

click_img = pygame.image.load("Mario.png")
click_img_jump = pygame.image.load("MarioJump.png")
logo_img = pygame.image.load("Store.png")
click_img = pygame.transform.scale(click_img, (300, 261))
click_img_jump = pygame.transform.scale(click_img_jump, (300, 261))

click_rect = click_img.get_rect(topleft=(150, 30))
logo_rect = logo_img.get_rect(topleft=(180, 540))
base_click_y = click_rect.top

# === GAME VARIABLES ===
score = 0
ppc = 1
cost = 100
jump_frames = 18
jump_timer = 0
jumping = False

# === MAIN GAME LOOP ===
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if click_rect.collidepoint(event.pos):
                score = score + ppc
                jump_timer = jump_frames

            if logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost
                ppc = ppc + 1
                cost = int(cost * 1.5)

    # Move Pete up and down for a short jump on every click.
    if jump_timer > 0:
        jumping = True
        elapsed = jump_frames - jump_timer
        progress = elapsed / jump_frames
        click_rect.top = base_click_y - round(36 * math.sin(math.pi * progress))
        jump_timer -= 1
    else:
        jumping = False
        click_rect.top = base_click_y

    # --- Draw everything to the screen ---
    screen.fill((22, 79, 146))

    pygame.draw.rect(screen, "white", pygame.Rect(0,0,1000,300))
    if jumping:
        screen.blit(click_img_jump, click_rect)
    else:
        screen.blit(click_img, click_rect)

    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 460))

    if score >= cost:
        screen.blit(logo_img, logo_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

# ----- end of Step 5 -----
