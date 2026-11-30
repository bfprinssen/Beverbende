
class Pot:
    def __init__(self, x=405, y=255, breedte=90, hoogte=126):
        self.rect = pygame.Rect(x, y, breedte, hoogte)

    def tekenen(self):
        kleur = GRAY if self.rect.collidepoint(
            pygame.mouse.get_pos()) else WHITE
        pygame.draw.rect(screen, kleur, self.rect)
        text = font.render(str(potWaarde), True, BLACK)
        screen.blit(text, text.get_rect(center=self.rect.center))

    def verwerk_event(self, event):
        global potWaarde
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                potWaarde = pakken()
