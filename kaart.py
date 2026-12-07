from drawFunction import Knop
import random
# Scherm is 1000 x 800, een kaart 100 x 140 (x en y zijn de linkerbovenhoek).
# Vier rijen onder elkaar met 60 pixels ruimte ertussen:
#   tegenstander y=30, pot y=230, getoonde kaart y=430, speler y=630
posities = {
    "tegenstander": [{"x": 270, "y": 30},  {"x": 390, "y": 30},  {"x": 510, "y": 30},  {"x": 630, "y": 30}],
    "pot": {
        "trekstapel":  {"x": 390, "y": 230},
        "aflegstapel": {"x": 510, "y": 230},
    },
    # kaart die je aan de speler laat zien (bijv. net getrokken of gespiekt)
    "getoond":      {"x": 450, "y": 430},
    # kaart die de CPU getoond krijgt: rechts naast de pot
    "getoond_cpu":  {"x": 750, "y": 230},
    "speler":       [{"x": 270, "y": 630}, {"x": 390, "y": 630}, {"x": 510, "y": 630}, {"x": 630, "y": 630}],
}


kaart = [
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


def pakken():
    gepakteKaart = kaart[random.randint(0, (len(kaart)) - 1)]
    kaart.remove(gepakteKaart)
    if gepakteKaart == 10:
        return "Ruilen"
    elif gepakteKaart == 11:
        return "Spieken"
    return str(gepakteKaart)


kaarten_speler = [
    Knop(pakken(), None, posities["speler"][0]["x"],
         posities["speler"][0]["y"], "kaart"),
    Knop(pakken(), None, posities["speler"][1]["x"],
         posities["speler"][1]["y"], "kaart"),
    Knop(pakken(), None, posities["speler"][2]["x"],
         posities["speler"][2]["y"], "kaart"),
    Knop(pakken(), None, posities["speler"][3]["x"],
         posities["speler"][3]["y"], "kaart")
]

kaarten_cpu = [
    Knop(pakken(), None, posities["tegenstander"][0]["x"],
         posities["tegenstander"][0]["y"], "kaart"),
    Knop(pakken(), None, posities["tegenstander"][1]["x"],
         posities["tegenstander"][1]["y"], "kaart"),
    Knop(pakken(), None, posities["tegenstander"][2]["x"],
         posities["tegenstander"][2]["y"], "kaart"),
    Knop(pakken(), None, posities["tegenstander"][3]["x"],
         posities["tegenstander"][3]["y"], "kaart",)
]


def geefActie(positie, actie):
    kaarten_speler[positie].actie = actie


def nieuweKaart(kaart):
    kaart.label = pakken()
