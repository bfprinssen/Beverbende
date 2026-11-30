import pygame
from kleuren import *

# Lettertype één keer maken in plaats van bij elke aanroep (60x per seconde)
pygame.font.init()
font = pygame.font.Font(None, 32)

# Maten, op één plek. Zowel tekenen() als Knop gebruiken deze.
KNOP_BREEDTE = 200
KNOP_HOOGTE = 50
KAART_BREEDTE = 100
KAART_HOOGTE = 140


def tekenen(screen, label, labelInvisible, type, function=None, x=None, y=None, width=None, length=None):

    if type == "button":
        width = KNOP_BREEDTE
        length = KNOP_HOOGTE
    elif type == "card":
        width = KAART_BREEDTE
        length = KAART_HOOGTE

    object = pygame.draw.rect(screen, White, (x, y, width, length))
    if not labelInvisible:
        tekst = font.render(label, True, Black)   # True = gladde randen
        tekst_rect = tekst.get_rect(center=object.center)
        screen.blit(tekst, tekst_rect)


class Knop:
    def __init__(self, label, actie, x, y, text=""):
        self.label = label      # tekst op de knop
        self.actie = actie      # functie die uitgevoerd wordt bij een klik
        self.text = text        # extra uitleg over de knop (optioneel)
        self.rect = pygame.Rect(x, y, KNOP_BREEDTE, KNOP_HOOGTE)

    def druk_in(self):
        # voer de actie uit en geef terug wat die actie teruggeeft
        return self.actie()

    def is_geklikt(self, pos):
        # True als de muis (pos) binnen de knop zit
        return self.rect.collidepoint(pos)

    def teken(self, screen):
        # teken de knop op het scherm met het label
        tekenen(screen, self.label, False, "button",
                None, self.rect.x, self.rect.y)
