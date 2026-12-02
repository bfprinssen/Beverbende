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


def spelen(screen):
    global ruilenState
    for kaart in kaarten_speler:
        kaart.tekenen(screen)
    for kaart in kaarten_cpu:
        kaart.tekenen(screen)
    trekstapel.tekenen(screen)
    aflegstapel.tekenen(screen)
    labelTrekstapel.tekenen(screen)
    labelAflegstapel.tekenen(screen)
    if ruilenState:
        ruilHint = Label(
            500, 600, "Klik op een kaart van de tegenstander om te ruilen of klik skip.")
        ruilHint.tekenen(screen)
        skipKnop.tekenen(screen)


def spelen_klik(pos):
    global beurtSpeler, ruilenState, beurtRuilenComputer
    for kaart in kaarten_speler:
        if kaart.is_geklikt(pos):
            kaartActie(kaart)
    if trekstapel.is_geklikt(pos):
        trekstapelAction()
    if aflegstapel.is_geklikt(pos):
        aflegstapelAction()
    if skipKnop.is_geklikt(pos):
        trekstapel.label = ""
        beurtSpeler = False
        ruilenState = False
    if ruilenState:
        ruilen(pos)


def trekstapelAction():
    global potActief
    if beurtSpeler and not potActief:
        trekstapel.label = "ruilen"  # TEST####
    if trekstapel.label.lower() == "ruilen":
        global ruilenState
        ruilenState = True
    elif trekstapel.label.lower() == "spieken":
        spieken()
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
        kaart.label = trekstapel.label
        trekstapel.label = ""
        beurtSpeler = True
        potActief = False


def ruilen(pos):
    global beurtSpeler, ruilenState, beurtRuilenComputer, gekozenCPUkaart
    if beurtRuilenComputer:
        for kaart in kaarten_cpu:
            if kaart.is_geklikt(pos):
                print(f"Kaart: {kaart.label} geselecteerd.")
                gekozenCPUkaart = kaart        # was: kaartCPU = kaart.label
                beurtRuilenComputer = False
    else:
        for kaart in kaarten_speler:
            if kaart.is_geklikt(pos):
                print(f"{kaart.label} van speler geselcteerd.")
                kaart.label, gekozenCPUkaart.label = gekozenCPUkaart.label, kaart.label
                trekstapel.label = ""
                beurtSpeler = False
                ruilenState = False
