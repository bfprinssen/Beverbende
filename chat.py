"""Een eerste speelbare Pygame-versie van Beverbende.

Besturing:
- Klik op Trek kaart of Pak aflegkaart.
- Klik daarna op een van je kaarten om die te vervangen.
- Klik op Stoppen als je denkt dat je een lage score hebt.
"""

import random
import pygame


pygame.init()

BREEDTE = 1000
HOOGTE = 720
SCHERM = pygame.display.set_mode((BREEDTE, HOOGTE))
pygame.display.set_caption("Beverbende")
KLOK = pygame.time.Clock()

# Kleuren
GROEN = (29, 105, 74)
DIEP_GROEN = (18, 76, 54)
LICHT = (246, 242, 221)
WIT = (255, 255, 255)
DONKER = (30, 35, 35)
BLAUW = (46, 90, 145)
GOUD = (230, 181, 54)
PAARS = (133, 80, 165)
ORANJE = (205, 111, 43)
GRIJS = (105, 112, 109)

# Lettertypes
LETTER_GROOT = pygame.font.Font(None, 48)
LETTER_MIDDEN = pygame.font.Font(None, 32)
LETTER_KLEIN = pygame.font.Font(None, 24)

# Kaarten en knoppen
KAART_BREEDTE = 96
KAART_HOOGTE = 136
KAART_X = [75, 195, 315, 435]
COMPUTER_Y = 150
SPELER_Y = 465

TREK_KNOP = pygame.Rect(70, 640, 200, 48)
AFLEG_KNOP = pygame.Rect(290, 640, 200, 48)
STOP_KNOP = pygame.Rect(510, 640, 200, 48)
NIEUW_KNOP = pygame.Rect(790, 24, 160, 44)


def maak_stapel():
    """Maak de stapel volgens de aantallen uit de spelregelcommentaren."""
    kaarten = []
    for nummer in range(9):
        kaarten.extend([nummer] * 4)
    kaarten.extend([9] * 9)
    kaarten.extend([10] * 9)  # Ruilkaart
    kaarten.extend([11] * 7)  # Spiekkaart
    random.shuffle(kaarten)
    return kaarten


def trek_nummer_voor_hand():
    """Deel alleen cijferkaarten uit; actiekaarten gaan terug in de stapel."""
    tijdelijk = []
    while trekstapel:
        kaart = trekstapel.pop()
        if kaart <= 9:
            trekstapel.extend(tijdelijk)
            random.shuffle(trekstapel)
            return kaart
        tijdelijk.append(kaart)

    trekstapel.extend(tijdelijk)
    random.shuffle(trekstapel)
    return 0


def trek_kaart():
    """Trek een kaart; schud de aflegstapel opnieuw als dat nodig is."""
    if not trekstapel and len(aflegstapel) > 1:
        bovenste = aflegstapel.pop()
        trekstapel.extend(aflegstapel)
        aflegstapel.clear()
        aflegstapel.append(bovenste)
        random.shuffle(trekstapel)

    if trekstapel:
        return trekstapel.pop()
    return None


def nieuw_spel():
    global trekstapel, aflegstapel
    global speler_kaarten, computer_kaarten
    global computer_geheugen, computer_stopt
    global beurt, fase, getrokken_kaart, mag_afleggen
    global gekozen_computer_kaart, spiek_index, spiek_tot
    global start_onthouden_tot, computer_beurt_tot
    global ronde_stopt, spel_klaar, bericht

    trekstapel = maak_stapel()
    speler_kaarten = [trek_nummer_voor_hand() for _ in range(4)]
    computer_kaarten = [trek_nummer_voor_hand() for _ in range(4)]
    # De computer kent bij de start ook alleen zijn buitenste kaarten.
    computer_geheugen = [computer_kaarten[0], None, None, computer_kaarten[3]]
    bovenste = trek_kaart()
    aflegstapel = [0 if bovenste is None else bovenste]

    beurt = "speler"
    fase = "onthouden"
    getrokken_kaart = None
    mag_afleggen = False
    gekozen_computer_kaart = None
    spiek_index = None
    spiek_tot = 0
    start_onthouden_tot = pygame.time.get_ticks() + 5000
    computer_beurt_tot = 0
    ronde_stopt = False
    computer_stopt = False
    spel_klaar = False
    bericht = "Onthoud je buitenste kaarten. Je hebt vijf seconden."


def kaart_naam(kaart):
    if kaart == 10:
        return "RUIL"
    if kaart == 11:
        return "SPIEK"
    return str(kaart)


def teken_tekst(tekst, x, y, kleur=WIT, font=LETTER_MIDDEN, midden=False):
    afbeelding = font.render(str(tekst), True, kleur)
    plek = afbeelding.get_rect()
    if midden:
        plek.center = (x, y)
    else:
        plek.topleft = (x, y)
    SCHERM.blit(afbeelding, plek)


def teken_kaart(x, y, kaart=None, open=False, geselecteerd=False):
    vak = pygame.Rect(x, y, KAART_BREEDTE, KAART_HOOGTE)
    if open:
        pygame.draw.rect(SCHERM, LICHT, vak, border_radius=12)
        rand = GOUD if geselecteerd else (224, 224, 208)
        pygame.draw.rect(SCHERM, rand, vak, width=4, border_radius=12)

        if kaart == 10:
            kleur = PAARS
        elif kaart == 11:
            kleur = ORANJE
        else:
            kleur = DONKER

        teken_tekst(kaart_naam(kaart), vak.centerx,
                    vak.centery, kleur, LETTER_GROOT, True)
    else:
        pygame.draw.rect(SCHERM, BLAUW, vak, border_radius=12)
        pygame.draw.rect(SCHERM, LICHT, vak, width=3, border_radius=12)
        pygame.draw.rect(SCHERM, (91, 133, 182),
                         vak.inflate(-14, -14), width=2, border_radius=8)
        teken_tekst("B", vak.centerx, vak.centery, LICHT, LETTER_GROOT, True)


def teken_knop(vak, tekst, aan=True):
    kleur = (76, 131, 97) if aan else GRIJS
    pygame.draw.rect(SCHERM, kleur, vak, border_radius=10)
    pygame.draw.rect(SCHERM, LICHT, vak, width=2, border_radius=10)
    teken_tekst(tekst, vak.centerx, vak.centery, WIT, LETTER_KLEIN, True)


def speler_kaart_bekend(index, nu):
    if spel_klaar:
        return True
    if fase == "onthouden" and index in (0, 3):
        return True
    if fase == "spiek_laat_zien" and index == spiek_index and nu < spiek_tot:
        return True
    return False


def teken_spel():
    nu = pygame.time.get_ticks()
    SCHERM.fill(GROEN)
    pygame.draw.rect(SCHERM, DIEP_GROEN, (18, 18, BREEDTE -
                     36, HOOGTE - 36), width=3, border_radius=20)

    teken_tekst("BEVERBENDE", 42, 28, LICHT, LETTER_GROOT)
    teken_tekst("Doel: eindig met zo weinig mogelijk punten.",
                45, 79, LICHT, LETTER_KLEIN)
    teken_tekst("Computer", 76, 110, LICHT, LETTER_MIDDEN)
    teken_tekst("Jij", 76, 425, LICHT, LETTER_MIDDEN)

    # Computerkaarten blijven dicht tot de puntentelling.
    for index, x in enumerate(KAART_X):
        teken_kaart(x, COMPUTER_Y, computer_kaarten[index], open=spel_klaar)

    # Jouw kaarten zijn bij het begin alleen aan de buitenkant zichtbaar.
    for index, x in enumerate(KAART_X):
        is_open = speler_kaart_bekend(index, nu)
        teken_kaart(x, SPELER_Y, speler_kaarten[index], open=is_open)

    # Trekstapel of de kaart die je net hebt getrokken.
    if getrokken_kaart is not None and fase == "vervangen":
        teken_kaart(660, 292, getrokken_kaart, open=True)
        teken_tekst("Jouw kaart", 708, 270, LICHT, LETTER_KLEIN, True)
    else:
        teken_kaart(660, 292, open=False)
        teken_tekst(f"Trekstapel ({len(trekstapel)})",
                    708, 270, LICHT, LETTER_KLEIN, True)

    bovenste_afleg = aflegstapel[-1] if aflegstapel else None
    teken_kaart(810, 292, bovenste_afleg, open=bovenste_afleg is not None)
    teken_tekst("Aflegstapel", 858, 270, LICHT, LETTER_KLEIN, True)

    # Een korte melding over de huidige actie.
    pygame.draw.rect(SCHERM, DIEP_GROEN, (55, 375, 890, 42), border_radius=9)
    teken_tekst(bericht, 500, 396, WIT, LETTER_KLEIN, True)

    if spel_klaar:
        teken_tekst(f"Jouw score: {sum(speler_kaarten)}",
                    500, 481, LICHT, LETTER_MIDDEN, True)
        teken_tekst(
            f"Score computer: {sum(computer_kaarten)}", 500, 516, LICHT, LETTER_MIDDEN, True)
        teken_tekst("Klik op Nieuw spel om nog een potje te spelen.",
                    500, 562, LICHT, LETTER_KLEIN, True)
    elif beurt == "speler":
        if fase == "onthouden":
            instructie = "Onthoud de twee zichtbare kaarten."
        elif fase == "keuze":
            instructie = "Kies: trek een kaart, pak de aflegkaart of stop."
        elif fase == "vervangen":
            instructie = "Klik op een eigen kaart om die te vervangen."
        elif fase == "ruil_computer":
            instructie = "Ruilkaart: klik eerst op een kaart van de computer."
        elif fase == "ruil_speler":
            instructie = "Klik nu op je eigen kaart die je wilt ruilen."
        elif fase == "spieken":
            instructie = "Spiekkaart: klik op een van je eigen kaarten."
        elif fase == "spiek_laat_zien":
            instructie = "Onthoud de kaart; daarna is je beurt voorbij."
        else:
            instructie = ""
        teken_tekst(instructie, 500, 598, LICHT, LETTER_KLEIN, True)
    else:
        teken_tekst("De computer is aan de beurt...",
                    500, 598, LICHT, LETTER_KLEIN, True)

    if fase == "vervangen":
        teken_knop(TREK_KNOP, "Trekstapel", False)
        teken_knop(AFLEG_KNOP, "Kaart afleggen", mag_afleggen)
        teken_knop(STOP_KNOP, "Stoppen", False)
    elif beurt == "speler" and fase == "keuze" and not spel_klaar:
        teken_knop(TREK_KNOP, "Trek kaart")
        teken_knop(AFLEG_KNOP, "Pak aflegkaart", bool(aflegstapel))
        teken_knop(STOP_KNOP, "Stoppen")
    else:
        teken_knop(TREK_KNOP, "Trek kaart", False)
        teken_knop(AFLEG_KNOP, "Pak aflegkaart", False)
        teken_knop(STOP_KNOP, "Stoppen", False)

    teken_knop(NIEUW_KNOP, "Nieuw spel")
    pygame.display.flip()


def begin_met_kaart(kaart, uit_trekstapel):
    global fase, getrokken_kaart, mag_afleggen, bericht

    if kaart == 10:
        fase = "ruil_computer"
        getrokken_kaart = None
        bericht = "Je trok een ruilkaart. Kies een kaart van de computer."
    elif kaart == 11:
        fase = "spieken"
        getrokken_kaart = None
        bericht = "Je trok een spiekkaart. Kies een eigen kaart om te bekijken."
    else:
        fase = "vervangen"
        getrokken_kaart = kaart
        mag_afleggen = uit_trekstapel
        bericht = f"Je trok {kaart}. Vervang een kaart of leg deze af."


def einde_spelerbeurt():
    global beurt, fase, getrokken_kaart, computer_beurt_tot, bericht
    beurt = "computer"
    if computer_stopt:
        einde_spel()
        return
    fase = "wacht_computer"
    getrokken_kaart = None
    computer_beurt_tot = pygame.time.get_ticks() + 900
    bericht = "De computer denkt na..."


def rondestop():
    global ronde_stopt, beurt, fase, computer_beurt_tot, bericht
    ronde_stopt = True
    beurt = "computer"
    fase = "wacht_computer"
    computer_beurt_tot = pygame.time.get_ticks() + 900
    bericht = "Je stopt. De computer krijgt nog één laatste beurt."


def computer_beurt():
    global beurt, fase, spel_klaar, bericht, computer_geheugen, computer_stopt

    # Onbekende computerkaarten tellen voorlopig als 6, zoals in je tekstcode.
    gezien = [6 if kaart is None else kaart for kaart in computer_geheugen]

    # De computer pakt de aflegkaart als die lager is dan zijn hoogste bekende kaart.
    if aflegstapel and aflegstapel[-1] <= 9 and aflegstapel[-1] < max(gezien):
        kaart = aflegstapel.pop()
    else:
        kaart = trek_kaart()

    if kaart is None:
        bericht = "De stapel is leeg. De puntentelling begint."
        einde_spel()
        return

    if kaart == 10:
        eigen_index = gezien.index(max(gezien))
        andere_index = random.randrange(4)
        computer_kaarten[eigen_index], speler_kaarten[andere_index] = (
            speler_kaarten[andere_index], computer_kaarten[eigen_index]
        )
        computer_geheugen[eigen_index] = None
        bericht = "De computer gebruikt een ruilkaart."
    elif kaart == 11:
        spiek_index_computer = random.randrange(4)
        computer_geheugen[spiek_index_computer] = computer_kaarten[spiek_index_computer]
        bericht = "De computer gebruikt een spiekkaart."
    else:
        slechtste_index = gezien.index(max(gezien))
        if kaart < gezien[slechtste_index]:
            aflegstapel.append(computer_kaarten[slechtste_index])
            computer_kaarten[slechtste_index] = kaart
            computer_geheugen[slechtste_index] = kaart
            bericht = f"De computer ruilt een kaart voor {kaart}."
        else:
            aflegstapel.append(kaart)
            bericht = "De computer legt een kaart af."

    if ronde_stopt:
        einde_spel()
    elif sum(computer_kaarten) < 10:
        computer_stopt = True
        beurt = "speler"
        fase = "keuze"
        bericht = "De computer stopt. Jij krijgt nog één laatste beurt."
    else:
        beurt = "speler"
        fase = "keuze"


def einde_spel():
    global spel_klaar, fase, beurt, bericht
    spel_klaar = True
    fase = "klaar"
    beurt = "geen"
    speler_score = sum(speler_kaarten)
    computer_score = sum(computer_kaarten)

    if speler_score < computer_score:
        bericht = "Jij wint! Je hebt de laagste score."
    elif speler_score > computer_score:
        bericht = "De computer wint deze ronde."
    else:
        bericht = "Gelijkspel! Jullie hebben dezelfde score."


def klik_op_spelerkaart(pos):
    for index, x in enumerate(KAART_X):
        vak = pygame.Rect(x, SPELER_Y, KAART_BREEDTE, KAART_HOOGTE)
        if vak.collidepoint(pos):
            return index
    return None


def klik_op_computerkaart(pos):
    for index, x in enumerate(KAART_X):
        vak = pygame.Rect(x, COMPUTER_Y, KAART_BREEDTE, KAART_HOOGTE)
        if vak.collidepoint(pos):
            return index
    return None


def verwerk_klik(pos):
    global fase, getrokken_kaart, bericht
    global gekozen_computer_kaart, spiek_index, spiek_tot, computer_geheugen

    if NIEUW_KNOP.collidepoint(pos):
        nieuw_spel()
        return

    if spel_klaar or beurt != "speler":
        return

    if fase == "vervangen":
        index = klik_op_spelerkaart(pos)
        if index is not None:
            oude_kaart = speler_kaarten[index]
            speler_kaarten[index] = getrokken_kaart
            aflegstapel.append(oude_kaart)
            bericht = f"Je ruilde je kaart voor {getrokken_kaart}."
            einde_spelerbeurt()
        elif AFLEG_KNOP.collidepoint(pos) and mag_afleggen:
            aflegstapel.append(getrokken_kaart)
            bericht = f"Je hebt {getrokken_kaart} afgelegd."
            einde_spelerbeurt()
        return

    if fase == "ruil_computer":
        gekozen_computer_kaart = klik_op_computerkaart(pos)
        if gekozen_computer_kaart is not None:
            fase = "ruil_speler"
            bericht = "Kies nu een van je eigen kaarten om te ruilen."
        return

    if fase == "ruil_speler":
        index = klik_op_spelerkaart(pos)
        if index is not None:
            speler_kaarten[index], computer_kaarten[gekozen_computer_kaart] = (
                computer_kaarten[gekozen_computer_kaart], speler_kaarten[index]
            )
            computer_geheugen[gekozen_computer_kaart] = None
            bericht = "De kaarten zijn geruild."
            einde_spelerbeurt()
        return

    if fase == "spieken":
        index = klik_op_spelerkaart(pos)
        if index is not None:
            spiek_index = index
            spiek_tot = pygame.time.get_ticks() + 2500
            fase = "spiek_laat_zien"
            bericht = f"Je kaart is {speler_kaarten[index]}. Onthoud hem goed!"
        return

    if fase != "keuze":
        return

    if TREK_KNOP.collidepoint(pos):
        kaart = trek_kaart()
        if kaart is None:
            einde_spel()
        else:
            begin_met_kaart(kaart, uit_trekstapel=True)
    elif AFLEG_KNOP.collidepoint(pos) and aflegstapel:
        kaart = aflegstapel.pop()
        begin_met_kaart(kaart, uit_trekstapel=False)
    elif STOP_KNOP.collidepoint(pos):
        if computer_stopt:
            einde_spel()
        else:
            rondestop()


def werk_spel_bij():
    global fase, bericht, spiek_index
    nu = pygame.time.get_ticks()

    if fase == "onthouden" and nu >= start_onthouden_tot:
        fase = "keuze"
        bericht = "Jouw beurt. Wat wil je doen?"

    if fase == "spiek_laat_zien" and nu >= spiek_tot:
        spiek_index = None
        einde_spelerbeurt()

    if fase == "wacht_computer" and nu >= computer_beurt_tot:
        computer_beurt()


nieuw_spel()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            verwerk_klik(event.pos)

    werk_spel_bij()
    teken_spel()
    KLOK.tick(60)

pygame.quit()
