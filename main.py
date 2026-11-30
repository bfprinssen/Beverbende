import pygame
from drawFunction import tekenen
from kleuren import *
from hoofdmenu import hoofdmenu, hoofdmenu_klik
from uitleg import uitleg, uitleg_klik

# 1. Initialize all imported Pygame modules
num_pass, num_fail = pygame.init()

# 2. Create a window (width, height)
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Beverbende")
clock = pygame.time.Clock()
game_state = "hoofdmenu"
# 3. Main game loop
running = True
while running:
    for event in pygame.event.get():
        # Als er geklikt wordt
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "hoofdmenu":
                game_state = hoofdmenu_klik(event.pos)
            elif game_state == "uitleg":
                game_state = uitleg_klik(event.pos)
        # als het spel klaar is
        if event.type == pygame.QUIT:
            running = False
    # Tekenen
    screen.fill(TableGreen)
    if game_state == "hoofdmenu":
        hoofdmenu(screen)
    elif game_state == "uitleg":
        uitleg(screen)
    pygame.display.flip()      # Update the display
    clock.tick(60)             # Cap at 60 FPS

# 4. Clean up
pygame.quit()
