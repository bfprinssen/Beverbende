import pygame
from kleuren import *


def tekenen(screen, label, labelInvisible, type, function=None, x=None, y=None, width=None, length=None):
    font = pygame.font.Font(None, 32)

    if type == "button":
        width = 200
        length = 50
    elif type == "card":
        width = 100
        length = 140

    object = pygame.draw.rect(screen, White, (x, y, width, length))
    if not labelInvisible:
        tekst = font.render(label, True, Black)   # True = gladde randen
        tekst_rect = tekst.get_rect(center=object.center)
        screen.blit(tekst, tekst_rect)
