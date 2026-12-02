from kaart import *
from drawFunction import *

trekstapel = Knop("", None, posities["pot"]["trekstapel"]["x"],
                  posities["pot"]["trekstapel"]["y"], "kaart")
labelTrekstapel = Label(440, 200, "Trekstapel")

aflegstapel = Knop("", None, posities["pot"]["aflegstapel"]["x"],
                   posities["pot"]["aflegstapel"]["y"], "kaart")
labelAflegstapel = Label(560, 200, "Aflegstapel")


# Getoonde kaarten beginnen leeg (""): er is nog niets om te laten zien.
kaartVoorSpeler = Knop("", None, posities["getoond"]["x"],
                       posities["getoond"]["y"], "kaart")
kaartVoorCPU = Knop("", None, posities["getoond_cpu"]["x"],
                    posities["getoond_cpu"]["y"], "kaart")

beurtSpeler = True
potActief = False


def spelen(screen):
    for kaart in kaarten_speler:
        kaart.tekenen(screen)
    for kaart in kaarten_cpu:
        kaart.tekenen(screen)
    trekstapel.tekenen(screen)
    aflegstapel.tekenen(screen)
    labelTrekstapel.tekenen(screen)
    labelAflegstapel.tekenen(screen)
    trekstapel.actie = lambda k = trekstapel: nieuweKaart(k)


def spelen_klik(pos):
    for kaart in kaarten_speler:
        if kaart.is_geklikt(pos):
            kaartRuilen(kaart)
    if trekstapel.is_geklikt(pos):
        trekstapelAction()
    if aflegstapel.is_geklikt(pos):
        aflegstapelAction()
    return None


def nieuweKaart(kaart):
    kaart.label = pakken()


def trekstapelAction():
    global potActief
    if beurtSpeler and not potActief:
        trekstapel.label = pakken()
        potActief = True


def aflegstapelAction():
    global potActief
    global beurtSpeler
    if beurtSpeler and potActief:
        aflegstapel.label = trekstapel.label
        trekstapel.label = ""
    potActief = True
    beurtSpeler = False


def kaartRuilen(kaart):
    global beurtSpeler, potActief
    if beurtSpeler and potActief:
        kaart.label = trekstapel.label
        trekstapel.label = ""
        beurtSpeler = False
        potActief = False


def kaartRuilen():
    pass
