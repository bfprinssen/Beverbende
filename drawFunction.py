import pygame
from kleuren import *

# Lettertype één keer maken in plaats van bij elke aanroep (60x per seconde)
pygame.font.init()
font = pygame.font.Font(None, 32)

# Maten, op één plek. Knop gebruikt deze voor tekenen én klikken.
KNOP_BREEDTE = 200
KNOP_HOOGTE = 50
KAART_BREEDTE = 100
KAART_HOOGTE = 140


class Knop:
    def __init__(self, label, actie, x, y, type="button", text=""):
        self.label = label      # tekst op de knop
        self.actie = actie      # functie die uitgevoerd wordt bij een klik
        self.type = type        # "button" of "card", bepaalt de maat
        self.text = text        # extra uitleg over de knop (optioneel)

        if type == "card":
            width, length = KAART_BREEDTE, KAART_HOOGTE
        else:
            width, length = KNOP_BREEDTE, KNOP_HOOGTE
        # Dezelfde rechthoek voor tekenen én klikken
        self.rect = pygame.Rect(x, y, width, length)

    def druk_in(self):
        # voer de actie uit en geef terug wat die actie teruggeeft
        return self.actie()

    def is_geklikt(self, pos):
        # True als de muis (pos) binnen de knop zit
        return self.rect.collidepoint(pos)

    def tekenen(self, screen, labelInvisible=False):
        # teken de rechthoek op de plek en in de maat van self.rect
        pygame.draw.rect(screen, White, self.rect)
        if not labelInvisible:
            tekst = font.render(self.label, True, Black)   # True = gladde randen
            tekst_rect = tekst.get_rect(center=self.rect.center)
            screen.blit(tekst, tekst_rect)
