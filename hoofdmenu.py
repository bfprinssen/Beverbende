# Hoofdmenu

# zie whiteboard hoe het eruit ziet.

# Uitleg roept uitleg functie aan

# start game maakt keuze. Zie hoofdmenu flowchart op ondedrive.

# keuze 1: Tegen de computer

# Keuze 2: tegen andere speler (to be continued)

# Als keuze 1 is: zet Start Game op true en roep start game funtie uit.
from drawFunction import tekenen
import pygame


def hoofdmenu(screen):
    logo = pygame.image.load("images/beverbende_logo.png").convert_alpha()
    screen.blit(logo, logo.get_rect(center=(400, 120)))
    tekenen(screen, "Start Game", False, "button", None, 300, 260)
