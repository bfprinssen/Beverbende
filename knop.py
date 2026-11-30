
import main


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
