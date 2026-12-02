# Uitleg-scherm: hier komt de uitleg van het spel.
import pygame
from drawFunction import Knop
from kleuren import *

terug_knop = Knop("Terug", lambda: "hoofdmenu", 400, 650)

font = None


def uitleg(screen):
    global font
    if font is None:
        font = pygame.font.Font(None, 36)

    tekst = font.render("Hier komt de uitleg van Beverbende.", True, White)
    screen.blit(tekst, tekst.get_rect(center=(500, 300)))

    terug_knop.tekenen(screen)


def uitleg_klik(pos):
    if terug_knop.is_geklikt(pos):
        return terug_knop.druk_in()
    return "uitleg"
