# Classes
from kaart import *
from knop import *
from pot import *

import os
import pygame
import random
import time

pygame.init()

screen = pygame.display.set_mode((900, 600))
font = pygame.font.Font(None, 36)
pygame.display.set_caption("Beverbende")

WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
GREEN = (50, 150, 80)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

deck = [
    0, 0, 0, 0,
    1, 1, 1, 1,
    2, 2, 2, 2,
    3, 3, 3, 3,
    4, 4, 4, 4,
    5, 5, 5, 5,
    6, 6, 6, 6,
    7, 7, 7, 7,
    8, 8, 8, 8,
    9, 9, 9, 9, 9, 9, 9, 9, 9,
    10, 10, 10, 10, 10, 10, 10,  # ruilen
    11, 11, 11, 11, 11  # spieken
]

beurtPlayer = True
gameActive = False

speler1 = [0, 0, 0, 0]
speler2 = [0, 0, 0, 0]


def pakken():
    gepakteKaart = deck[random.randint(0, (len(deck)) - 1)]
    deck.remove(gepakteKaart)
    return gepakteKaart


def uitdelen():
    for x in range(len(speler1)):
        speler1[x] = pakken()
    for x in range(len(speler2)):
        speler2[x] = pakken()


kaartKnoppen = []   # de kaarten die op het scherm moeten staan

timerUitdelen = None
potWaarde = None
potRect = pygame.Rect(405, 300, 90, 126)


def tekenPot():
    rect = pygame.Rect(405, 300, 90, 126)   # 405 = gecentreerd
    kleur = GRAY if rect.collidepoint(pygame.mouse.get_pos()) else WHITE
    pygame.draw.rect(screen, kleur, rect)
    text = font.render(str(potWaarde), True, BLACK)
    screen.blit(text, text.get_rect(center=rect.center))


start = False


def startGame():
    global start
    start = True


uitdeel_knop = Knop("Start", startGame, 375, 270)
knoppen = [uitdeel_knop]
pot = Pot()
uitdelen()
running = True
while running:

    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        for knop in knoppen:
            knop.verwerk_event(event)
        pot.verwerk_event(event)

    # 2. TEKENEN
    screen.fill(GREEN)
    if potWaarde is not None:
        pot.tekenen()
    for knop in knoppen:
        knop.tekenen()
    for knop in kaartKnoppen:
        knop.tekenen()
    if start:
        knoppen.remove(uitdeel_knop)
        for positie in range(len(speler1)):
            if positie == 1 or positie == 2:
                # Kaarten van de speler op positie 2 en 3. Verbergen.
                kaart = kaartSpeler(1, positie, True)
                kaartKnoppen.append(kaart)
            else:
                # Kaarten van de speler op posititie 1 en 4. Laten zien
                kaart = kaartSpeler(1, positie, False)
                kaartKnoppen.append(kaart)
        for positie in range(len(speler2)):
            # Kaarten van de computer op alle posities. verbergen
            kaart = kaartSpeler(2, positie, True)
            kaartKnoppen.append(kaart)
            timerUitdelen = pygame.time.get_ticks()
        start = False
        potWaarde = pakken()
    if timerUitdelen is not None and pygame.time.get_ticks() - timerUitdelen >= 2000:
        for positie in range(len(speler1)):
            # Kaarten van de speler verbergen.
            kaart = kaartSpeler(1, positie, True)
            kaartKnoppen.append(kaart)
        timerUitdelen = None

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

pygame.display.flip()
clock.tick(60)

pygame.quit()
