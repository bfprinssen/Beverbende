# Hoofdmenu

# zie whiteboard hoe het eruit ziet.

# Uitleg roept uitleg functie aan

# start game maakt keuze. Zie hoofdmenu flowchart op ondedrive.

# keuze 1: Tegen de computer

# Keuze 2: tegen andere speler (to be continued)

# Als keuze 1 is: zet Start Game op true en roep start game funtie uit.
from drawFunction import tekenen
import pygame

# De plek van de knop, één keer opgeschreven.
START_KNOP = pygame.Rect(300, 260, 200, 50)
UITLEG_KNOP = pygame.Rect(300, 330, 200, 50)


def hoofdmenu(screen):
    logo = pygame.image.load("images/beverbende_logo.png").convert_alpha()
    screen.blit(logo, logo.get_rect(center=(400, 120)))
    # Tekenen: haal x en y uit START_KNOP in plaats van 300, 260 te typen
    tekenen(screen, "Start Game", False, "button",
            None, START_KNOP.x, START_KNOP.y)
    tekenen(screen, "Uitleg", False, "button",
            None, UITLEG_KNOP.x, UITLEG_KNOP.y)


def hoofdmenu_klik(pos):
    # Klikken: kijk of de muis binnen dezelfde START_KNOP zat
    if START_KNOP.collidepoint(pos):
        return "start"
    elif UITLEG_KNOP.collidepoint(pos):
        return "uitleg"
    return "hoofdmenu"
