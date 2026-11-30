import pygame
from drawFunction import tekenen
from kleuren import *
from hoofdmenu import hoofdmenu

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
    # event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(TableGreen)
    if game_state == "hoofdmenu":
        hoofdmenu(screen)
    pygame.display.flip()      # Update the display
    clock.tick(60)             # Cap at 60 FPS

# 4. Clean up
pygame.quit()
