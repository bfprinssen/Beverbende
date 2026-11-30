import pygame
import random

pygame.init()

screen = pygame.display.set_mode((900, 600))
font = pygame.font.Font(None, 36)
pygame.display.set_caption("Beverbende")

WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
GREEN = (50, 150, 80)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

# --- Spelgegevens ---
deck = []
speler1 = []   # begint leeg: pas na een klik op "Uitdelen" krijg je kaarten
speler2 = []


def uitleg():
    blokken = [
        ("Een nieuwe kaart:", "Een nieuwe kaart pakken is een kaart van de stapel pakken. Daarna heb je 1 keuze. Ga ik deze kaart ruilen voor een van mijn kaarten of niet?"
         "Als je een nieuwe kaart pakt heb je de keuze of je hem wilt ruilen. Het doel van het spel is om zo min mogelijk strafpunten te hebben aan het eind van het spel."),
        ("Stoppen:", "Als je denkt dat je de laagste strafpunten hebt dan iedereen moet je stoppen./n"
         "Vul 1 in in het menu. Alle spelers na jou mogen nog 1 beurt afmaken. Daarna worden alle kaarten opgeteld. \nDe gene met de laagste strafpunten wint."),
        ("De pot:",
         "In plaats van een nieuwe kaart pakken kan je ook een kaart van de pot pakken die door een andere speler werd verworpen."),
        ("Ruilen:", "Je kan je kaart ruilen met een kaart van een andere speler.\nDit kan je bijvoorbeeld doen als je ziet dat een speler een 0 van de pot pakt."),
        ("Spieken:", "Je kan een van je eigen kaart spieken! Handig als je er een bent vergeten."),
    ]
    blok_rects = [
        pygame.Rect(30, 30, 260, 220),
        pygame.Rect(320, 30, 260, 220),
        pygame.Rect(610, 30, 260, 220),
        pygame.Rect(175, 300, 260, 220),
        pygame.Rect(465, 300, 260, 220),
    ]
    blok_font = pygame.font.Font(None, 26)
    titel_font = pygame.font.Font(None, 32)

    uitleg_actief = True
    while uitleg_actief:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                uitleg_actief = False

        screen.fill(GREEN)
        for (titel, inhoud), rect in zip(blokken, blok_rects):
            pygame.draw.rect(screen, BLACK, rect)
            titel_tekst = titel_font.render(titel, True, WHITE)
            screen.blit(titel_tekst, (rect.x + 12, rect.y + 12))

            woorden = inhoud.split()
            regel = ""
            y = rect.y + 55
            for woord in woorden:
                nieuwe_regel = woord if not regel else regel + " " + woord
                if blok_font.size(nieuwe_regel)[0] <= rect.width - 24:
                    regel = nieuwe_regel
                else:
                    screen.blit(blok_font.render(regel, True, WHITE),
                                (rect.x + 12, y))
                    y += blok_font.get_linesize()
                    regel = woord
            if regel:
                screen.blit(blok_font.render(regel, True, WHITE),
                            (rect.x + 12, y))

        tekst = blok_font.render(
            "Druk op Escape om terug te gaan", True, WHITE)
        screen.blit(tekst, (30, 565))
        pygame.display.flip()
        clock.tick(60)


def maak_deck():
    nieuw = []
    for waarde in range(0, 9):      # 0 t/m 8: elk 4 keer
        nieuw += [waarde] * 4
    nieuw += [9] * 9
    nieuw += [10] * 7               # ruilen
    nieuw += [11] * 5               # spieken
    random.shuffle(nieuw)
    return nieuw


def uitdelen():
    # [:] past de bestaande lijst aan, zodat je geen 'global' nodig hebt
    deck[:] = maak_deck()
    speler1[:] = [deck.pop() for _ in range(4)]
    speler2[:] = [deck.pop() for _ in range(4)]


def kaartMaken(pos, waarde, user):
    x = 200 + pos * 120             # pos is 0, 1, 2, 3
    y = 400 if user else 50

    pygame.draw.rect(screen, WHITE, (x, y, 100, 150))
    text = font.render(str(waarde), True, BLACK)
    text_rect = text.get_rect(center=(x + 100 / 2, y + 150 / 2))
    screen.blit(text, text_rect)


<<<<<<< HEAD
class Knop:
    def __init__(self, naam, function, x, y, breedte=150, hoogte=60):
        self.naam = naam
        self.function = function
        self.rect = pygame.Rect(x, y, breedte, hoogte)

    def tekenen(self):
        kleur = GRAY if self.rect.collidepoint(
            pygame.mouse.get_pos()) else WHITE
        pygame.draw.rect(screen, kleur, self.rect)
        text = font.render(self.naam, True, BLACK)
        screen.blit(text, text.get_rect(center=self.rect.center))

    def verwerk_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.function()


# Let op: uitdelen ZONDER haakjes
uitdeel_knop = Knop("Uitdelen", uitdelen, 375, 270)
uitleg_knop = Knop("Uitleg", uitleg, 375, 350)

running = True
while running:

    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        uitdeel_knop.verwerk_event(event)
        uitleg_knop.verwerk_event(event)

    # 2. TEKENEN
    screen.fill(GREEN)

    for pos, waarde in enumerate(speler1):
        kaartMaken(pos, waarde, True)
    for pos, waarde in enumerate(speler2):
        kaartMaken(pos, waarde, False)
    uitdeel_knop.tekenen()
    uitleg_knop.tekenen()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
=======
gameActive = True
stapel = pakken()
ronde = 1
speler1 = [0, 0, 0, 0]
speler2 = [0, 0, 0, 0]
uitdelen()
speler2_see = [speler2[0], 6, 6, speler2[3]]
clearScreen()
slowPrint(f"Onthoud deze kaarten goed! {speler1[0]} | * | * | {speler1[3]}")
time.sleep(5)

while gameActive is True:
    if beurtPlayer is True:  # Beurt van de speler
        beurtPlayer = False
        clearScreen()
        slowPrint(
            f"Ronde: {ronde} \nHuididge speler: Jij \nJouw kaarten: * | * | * | * ")
        ronde = ronde + 1
        slowPrint(f"De bovenste kaart op de pot is {stapel}")
        mode = input(
            "Wat wil je doen? \n[1]Stoppen \n[2]Nieuwe kaart trekken \n[3]Pak de kaart van de stapel")
        if mode == "2":
            a = pakken()
            if a == 10:
                slowPrint(f"Jouw kaart is ruilen")
                if (input("Wil je ruilen? \n [1]Ja \n [2]Nee")) == "1":
                    ruilen()
                else:
                    continue
            elif a == 11:
                slowPrint(f"Jouw kaart is spieken")
                slowPrint(spieken())
                time.sleep(2)
                continue
            else:
                slowPrint(f"Jouw kaart is {a}")
                stapel = vervangen(int(a))
                continue
        elif mode == "1":
            gameActive = stoppen()
            break
        elif mode == "3":
            stapel = vervangen(stapel)
    elif beurtPlayer is False:  # beurt van de computer
        beurtPlayer = True
        score = speler2[0] + speler2[1] + speler2[2] + speler2[3]
        b_bot = pakken()
        if b_bot == 10:
            stapel = b_bot
        elif b_bot == 11:
            randomKaart = random.randint(0, 3)
            speler2_see[randomKaart] = speler2[randomKaart]
        elif b_bot < 6:
            veranderKaart = max(speler2_see)
            kaartIndex = speler2_see.index(veranderKaart)
            stapel = speler2[kaartIndex]
            speler2[kaartIndex] = b_bot
            speler2_see[kaartIndex] = b_bot
        elif stapel < 6:
            veranderKaart = max(speler2_see)
            kaartIndex = speler2_see.index(veranderKaart)
            speler2[kaartIndex], stapel = stapel, speler2[kaartIndex]
            speler2_see[kaartIndex] = stapel
        else:
            stapel = b_bot
        if score < 10:
            stoppen()
            break
        slowPrint("De computer heeft een kaart gepakt")
        time.sleep(2)
>>>>>>> origin/main
