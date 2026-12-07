# Uitleg-scherm: hier komt de uitleg van het spel.
import pygame
from drawFunction import Knop
from kleuren import *

terug_knop = Knop("Terug", lambda: "hoofdmenu", 50, 720)
Nkaart_knop = Knop("Nieuwe kaart", lambda: "nieuwe_kaart", 700, 210)
Stop_knop = Knop("Stoppen", lambda: "stop", 700, 270)
Pot_knop = Knop("De pot", lambda: "pot", 700, 330)
Ruil_knop = Knop("Ruilen", lambda: "ruil", 700, 390)
Spiek_knop = Knop("Spieken", lambda: "spieken", 700, 450)

font = pygame.font.Font(None, 32)
titel_font = pygame.font.Font(None, 48)
titel_font.set_bold(True)


def _teken_detail(screen, titel, regels):
    titel_tekst = titel_font.render(titel, True, Gold)
    screen.blit(titel_tekst, titel_tekst.get_rect(center=(500, 140)))

    y = 240
    for regel in regels:
        tekst = font.render(regel, True, White)
        screen.blit(tekst, tekst.get_rect(center=(500, y)))
        y += 50


def uitleg(screen):
    titel = titel_font.render("Spelregels", True, Gold)
    screen.blit(titel, titel.get_rect(center=(500, 70)))

    kop = font.render("Zo werkt het spel:", True, White)
    screen.blit(kop, (70, 155))

    regels = [
        "Elke speler krijgt vier gedekte kaarten.",
        "De kaarten hebben waarden van 0 tot",
        "en met 9.",
        "Aan het begin mag je alleen de twee",
        "buitenste kaarten van jezelf bekijken.",
        "Het doel is om zo min mogelijk",
        "strafpunten te hebben.",
        "Kies rechts een onderwerp voor meer uitleg.",
    ]
    y = 210
    for regel in regels:
        tekst = font.render(regel, True, White)
        screen.blit(tekst, (70, y))
        y += 40

    opties_kop = font.render("Kies een onderwerp:", True, White)
    screen.blit(opties_kop, (700, 155))

    for knop in (Nkaart_knop, Stop_knop, Pot_knop, Ruil_knop, Spiek_knop):
        knop.tekenen(screen)
    terug_knop.tekenen(screen)


def nieuwe_kaart(screen):
    _teken_detail(screen, "Nieuwe kaart", [
        "Pak een kaart van de trekstapel.",
        "Daarna kies je of je die ruilt voor een eigen kaart.",
    ])


def stop(screen):
    _teken_detail(screen, "Stoppen", [
        "Denk je de minste strafpunten te hebben?",
        "Dan kun je stoppen.",
        "De andere spelers mogen daarna nog een beurt afmaken.",
        "Daarna wint de speler met de minste strafpunten.",
    ])


def pot(screen):
    _teken_detail(screen, "De pot", [
        "In plaats van de trekstapel kun je een kaart uit de pot pakken.",
        "De pot bevat kaarten die door andere spelers zijn afgelegd.",
    ])


def ruil(screen):
    _teken_detail(screen, "Ruilen", [
        "Ruil een eigen kaart voor een kaart van een andere speler.",
        "Dat is handig als die kaart minder strafpunten heeft.",
    ])


def spieken(screen):
    _teken_detail(screen, "Spieken", [
        "Je kunt een eigen kaart bekijken als je niet meer weet",
        "welke kaart het is.",
    ])


def uitleg_klik(pos):
    if terug_knop.is_geklikt(pos):
        return terug_knop.druk_in()
    if Nkaart_knop.is_geklikt(pos):
        return Nkaart_knop.druk_in()
    if Stop_knop.is_geklikt(pos):
        return Stop_knop.druk_in()
    if Pot_knop.is_geklikt(pos):
        return Pot_knop.druk_in()
    if Ruil_knop.is_geklikt(pos):
        return Ruil_knop.druk_in()
    if Spiek_knop.is_geklikt(pos):
        return Spiek_knop.druk_in()
    return "uitleg"
