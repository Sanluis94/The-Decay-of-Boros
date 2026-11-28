import pygame

class UI:
    def __init__(self,surface):

        self.display_surface = surface

        self.health_bar = pygame.image.load('../animations/health_bar.png').convert_alpha()
        self.health_bar_topleft = (54,39)
        self.bar_max_width = 152
        self.bar_height = 4


    def show_health(self,current,full):
        self.display_surface.blit(self.health_bar,(20,10))
        current_health_ratio = max(0, min(1, current / full)) if full > 0 else 0
        current_bar_width = round(self.bar_max_width * current_health_ratio)
        health_bar_rect = pygame.Rect(self.health_bar_topleft, (current_bar_width,self.bar_height))
        pygame.draw.rect(self.display_surface, '#dc4949',health_bar_rect)

class Screen_Text:
    def __init__(self, surface):
        self.display_surface = surface
        self.font = pygame.font.Font(None, 32)
        self.hint_font = pygame.font.Font(None, 24)

    def show_text(self, title, chapter, unlocked_count, total):
        width, height = self.display_surface.get_size()
        pygame.draw.rect(self.display_surface, '#29223c', (30, height - 100, width - 60, 76), border_radius=12)
        heading = self.font.render(f'{chapter + 1}/{total} · {title}', True, '#ffcf83')
        hint = self.hint_font.render(
            f'{unlocked_count} de {total} disponíveis  |  A/D ou setas: navegar  |  Espaço: entrar',
            True, '#f3edf7',
        )
        self.display_surface.blit(heading, (54, height - 88))
        self.display_surface.blit(hint, (54, height - 54))
