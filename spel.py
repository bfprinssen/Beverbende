from kaart import *
from drawFunction import *

trekstapel = Knop("", None, posities["pot"]["trekstapel"]["x"],
                  posities["pot"]["trekstapel"]["y"], "kaart")
labelTrekstapel = Label(440, 200, "Trekstapel")

aflegstapel = Knop("", None, posities["pot"]["aflegstapel"]["x"],
                   posities["pot"]["aflegstapel"]["y"], "kaart")
labelAflegstapel = Label(560, 200, "Aflegstapel")

skipKnop = Knop("skip", None, 770, 675)

beurtSpeler = True
potActief = False
ruilenState = False
beurtRuilenComputer = True
gekozenCPUkaart = None
gespiekteKaart = None
spiekenState = False
startState = True
klaarKnop = Knop("klaar", None, 770, 675)


def spelen(screen):
    global ruilenState, beurtSpeler
    for kaart in kaarten_speler:
        kaart.tekenen(screen, True)
    for kaart in kaarten_cpu:
        kaart.tekenen(screen, True)
    if startState:
        kaarten_speler[0].tekenen(screen)   # links
        kaarten_speler[3].tekenen(screen)   # rechts
        startHint = Label(500, 600, "Onthoud je linker en rechter kaart.")
        startHint.tekenen(screen)
        klaarKnop.tekenen(screen)
    trekstapel.tekenen(screen)
    aflegstapel.tekenen(screen)
    labelTrekstapel.tekenen(screen)
    labelAflegstapel.tekenen(screen)
    if beurtSpeler:
        beurtSpelerState(screen)
        print("beurt speler")
    else:
        beurtSpeler = True
        print("beurt computer")


def spelen_klik(pos):
    global beurtSpeler, ruilenState, beurtRuilenComputer, startState
    if startState:
        if klaarKnop.is_geklikt(pos):
            startState = False
        return
    for kaart in kaarten_speler:
        if kaart.is_geklikt(pos):
            kaartActie(kaart)
    if trekstapel.is_geklikt(pos):
        trekstapelAction()
        return
    if aflegstapel.is_geklikt(pos):
        aflegstapelAction()
    if ruilenState and skipKnop.is_geklikt(pos):
        trekstapel.label = ""
        beurtSpeler = False
        ruilenState = False
    if ruilenState:
        ruilen(pos)
    if spiekenState:
        spieken(pos)


def trekstapelAction():
    global potActief
    if beurtSpeler and not potActief:
        trekstapel.label = pakken()  # TEST####
    if trekstapel.label.lower() == "ruilen":
        global ruilenState
        ruilenState = True
    elif trekstapel.label.lower() == "spieken":
        global spiekenState
        spiekenState = True
    potActief = True


def aflegstapelAction():
    global potActief
    global beurtSpeler
    if beurtSpeler and potActief:
        aflegstapel.label = trekstapel.label
    potActief = True
    beurtSpeler = False


def kaartActie(kaart):
    if trekstapel.label.isnumeric():
        kaartRuilen(kaart)


def kaartRuilen(kaart):
    global beurtSpeler, potActief
    if beurtSpeler and potActief:
        oudeKaart = kaart.label
        kaart.label = trekstapel.label
        trekstapel.label = ""
        aflegstapel.label = oudeKaart
        beurtSpeler = False
        potActief = False


def ruilen(pos):
    global beurtSpeler, ruilenState, beurtRuilenComputer, gekozenCPUkaart
    if beurtRuilenComputer:
        for kaart in kaarten_cpu:
            if kaart.is_geklikt(pos):
                print(f"Kaart: {kaart.label} geselecteerd.")
                gekozenCPUkaart = kaart
                beurtRuilenComputer = False
    else:
        for kaart in kaarten_speler:
            if kaart.is_geklikt(pos):
                print(f"{kaart.label} van speler geselcteerd.")
                kaart.label, gekozenCPUkaart.label = gekozenCPUkaart.label, kaart.label
                aflegstapel.label = trekstapel.label
                trekstapel.label = ""
                beurtSpeler = False
                ruilenState = False


def spieken(pos):
    global beurtSpeler, spiekenState, potActief, gespiekteKaart
    if gespiekteKaart is None:
        # klik 1: kaart kiezen
        for kaart in kaarten_speler:
            if kaart.is_geklikt(pos):
                gespiekteKaart = kaart
    elif klaarKnop.is_geklikt(pos):
        # klik 2: klaar met kijken
        aflegstapel.label = trekstapel.label
        trekstapel.label = ""
        gespiekteKaart = None
        spiekenState = False
        potActief = False
        beurtSpeler = False


def beurtSpelerState(screen):
    if ruilenState:
        ruilHint = Label(
            500, 600, "Klik op een kaart van de tegenstander om te ruilen of klik skip.")
        ruilHint.tekenen(screen)
        skipKnop.tekenen(screen)
    if spiekenState:
        if gespiekteKaart is None:
            spiekHint = Label(
                500, 600, "Klik op een van je kaarten om te spieken.")
            spiekHint.tekenen(screen)
        else:
            gespiekteKaart.tekenen(screen)
            klaarKnop.tekenen(screen)
