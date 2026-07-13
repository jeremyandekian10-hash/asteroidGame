import pygame

class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    def draw(self, screen):
        pygame.draw.rect(screen, "white", self.rect)

        font = pygame.font.Font(None, 36)
        text_surface = font.render(self.text, True, "black")

        screen.blit(
            text_surface,
            (
                self.rect.x + 20,
                self.rect.y + 10
            )
        )

    def clicked(self, pos):
        return self.rect.collidepoint(pos)