# logo.py
# Tekent het Beverbende-logo op een eigen surface.
# Gebruik:
#     from logo import maak_logo
#     logo = maak_logo()                  # één keer, na pygame.init()
#     screen.blit(logo, logo.get_rect(center=(400, 120)))   # elke frame

import pygame

# Kleuren van het logo
BRUIN = (120, 72, 36)
DONKERBRUIN = (78, 45, 20)
LICHTBRUIN = (190, 140, 90)
STAART = (95, 60, 35)
WIT = (255, 255, 255)
ZWART = (0, 0, 0)
ORANJE = (240, 160, 40)
SCHADUW = (40, 25, 10)


def teken_bever(surface, cx, cy):
    """Tekent een beverkop met staart, met (cx, cy) als midden van de kop."""
    # Staart achter de kop (platte ovaal met ruitjes)
    staart = pygame.Rect(0, 0, 70, 40)
    staart.center = (cx - 55, cy + 35)
    pygame.draw.ellipse(surface, STAART, staart)
    for i in range(1, 4):
        x = staart.left + i * staart.width // 4
        pygame.draw.line(surface, DONKERBRUIN, (x, staart.top + 6), (x, staart.bottom - 6), 2)
    pygame.draw.line(surface, DONKERBRUIN, (staart.left + 8, staart.centery),
                     (staart.right - 8, staart.centery), 2)

    # Oren
    for dx in (-38, 38):
        pygame.draw.circle(surface, DONKERBRUIN, (cx + dx, cy - 38), 16)
        pygame.draw.circle(surface, LICHTBRUIN, (cx + dx, cy - 38), 8)

    # Kop
    pygame.draw.circle(surface, BRUIN, (cx, cy), 55)
    pygame.draw.circle(surface, DONKERBRUIN, (cx, cy), 55, 3)

    # Ogen
    for dx in (-20, 20):
        pygame.draw.circle(surface, WIT, (cx + dx, cy - 15), 11)
        pygame.draw.circle(surface, ZWART, (cx + dx + 2, cy - 13), 6)
        pygame.draw.circle(surface, WIT, (cx + dx + 4, cy - 16), 2)

    # Snuit
    snuit = pygame.Rect(0, 0, 60, 40)
    snuit.center = (cx, cy + 18)
    pygame.draw.ellipse(surface, LICHTBRUIN, snuit)

    # Neus
    neus = pygame.Rect(0, 0, 22, 14)
    neus.center = (cx, cy + 8)
    pygame.draw.ellipse(surface, ZWART, neus)

    # Tanden
    for dx in (-9, 1):
        tand = pygame.Rect(cx + dx, cy + 26, 8, 16)
        pygame.draw.rect(surface, WIT, tand, border_radius=2)
        pygame.draw.rect(surface, DONKERBRUIN, tand, 1, border_radius=2)


def maak_logo(breedte=460, hoogte=170):
    """Maakt het logo en geeft het terug als pygame.Surface (met doorzichtige achtergrond)."""
    pygame.font.init()   # zodat het ook werkt als pygame.init() nog niet is aangeroepen

    logo = pygame.Surface((breedte, hoogte), pygame.SRCALPHA)

    # Bever links
    teken_bever(logo, 105, hoogte // 2)

    # Titel rechts van de bever
    font = pygame.font.Font(None, 72)
    font.set_bold(True)
    tekst = font.render("Beverbende", True, ORANJE)
    schaduw = font.render("Beverbende", True, SCHADUW)

    tekst_rect = tekst.get_rect(midleft=(175, hoogte // 2 - 10))
    logo.blit(schaduw, tekst_rect.move(3, 3))
    logo.blit(tekst, tekst_rect)

    # Lijn onder de titel
    lijn_y = tekst_rect.bottom + 8
    pygame.draw.line(logo, ORANJE, (tekst_rect.left, lijn_y), (tekst_rect.right, lijn_y), 4)

    return logo
