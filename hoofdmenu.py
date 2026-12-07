# Hoofdmenu

# zie whiteboard hoe het eruit ziet.

# Uitleg roept uitleg functie aan

# start game maakt keuze. Zie hoofdmenu flowchart op ondedrive.

# keuze 1: Tegen de computer

# Keuze 2: tegen andere speler (to be continued)

# Als keuze 1 is: zet Start Game op true en roep start game funtie uit.
import pygame
from drawFunction import Knop

# Elke knop geeft bij een klik het scherm terug waar je heen moet.
knoppen = [
    Knop("Start Game", lambda: "spelen", 400, 360),
    Knop("Uitleg", lambda: "uitleg", 400, 430),
]

# Het logo wordt één keer geladen, de eerste keer dat het menu getekend wordt.
# (convert_alpha werkt pas als het venster al bestaat.)
logo = None


def hoofdmenu(screen):
    global logo
    if logo is None:
        logo = pygame.image.load(
            "/home/ross/Informatica/basecamp/challengeWeek/Beverbende/images/beverbende_logo.png").convert_alpha()
    screen.blit(logo, logo.get_rect(center=(500, 160)))

    for knop in knoppen:
        knop.tekenen(screen)


def hoofdmenu_klik(pos):
    # Kijk welke knop geklikt is en geef het nieuwe scherm terug
    for knop in knoppen:
        if knop.is_geklikt(pos):
            return knop.druk_in()
    return "hoofdmenu"
