import pygame
from kleuren import *
from hoofdmenu import hoofdmenu, hoofdmenu_klik
from uitleg import (
    uitleg,
    uitleg_klik,
    nieuwe_kaart,
    stop,
    pot,
    ruil,
    spieken,
    terug_knop,
)
from kaart import *
from spel import *
from drawFunction import SCHERM_BREEDTE, SCHERM_HOOGTE

uitleg_schermen = {
    "nieuwe_kaart": nieuwe_kaart,
    "stop": stop,
    "pot": pot,
    "ruil": ruil,
    "spieken": spieken,
}

# 1. Initialize all imported Pygame modules
num_pass, num_fail = pygame.init()

# 2. Create a window (width, height)
screen = pygame.display.set_mode((SCHERM_BREEDTE, SCHERM_HOOGTE))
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
            elif game_state in uitleg_schermen and terug_knop.is_geklikt(event.pos):
                game_state = "uitleg"
            elif game_state == "spelen":
                spelen_klik(event.pos)
                # als het spel klaar is
        if event.type == pygame.QUIT:
            running = False
    # Tekenen
    screen.fill(TableGreen)
    if game_state == "hoofdmenu":
        hoofdmenu(screen)
    elif game_state == "uitleg":
        uitleg(screen)
    elif game_state in uitleg_schermen:
        uitleg_schermen[game_state](screen)
        terug_knop.tekenen(screen)
    elif game_state == "spelen":
        spelen(screen)
        # print("spelen")
    pygame.display.flip()      # Update the display
    clock.tick(10)             # Cap at 60 FPS

# 4. Clean up
pygame.quit()
