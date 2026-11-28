import pygame
from game_data import levels

class Narrator(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.sprites = []
        self.current_sprite = 0
        self.sprites.append(pygame.image.load('../animations/cat/1_Gato.png'))
        self.sprites.append(pygame.image.load('../animations/cat/2_Gato.png'))
        self.image = self.sprites[self.current_sprite]
        self.rect = self.image.get_rect()
        self.rect.topleft = [x,y]

    def animate(self):
        self.current_sprite += 0.05
        if self.current_sprite >= len(self.sprites):
            self.current_sprite = 0
        self.image = self.sprites[int(self.current_sprite)]

    def update(self):    
        self.animate()

class Text:
    def __init__(self,current_level,surface,create_level):
        self.create_level = create_level
        self.display_surface = surface
        self.current_level = current_level
        level_data = levels[self.current_level]
        self.title = level_data['title']
        self.title_font = pygame.font.Font(None, 58)
        self.font = pygame.font.Font(None, 34)
        self.lines = tuple(self.wrap_lines(level_data['level_text'], 660))
        self.narrator_sprites = pygame.sprite.Group()
        self.narrator = Narrator(810,244)
        self.narrator_sprites.add(self.narrator)

    def wrap_lines(self, message, max_width):
        for paragraph in message.split('\n\n'):
            line = ''
            for word in paragraph.split():
                candidate = f'{line} {word}'.strip()
                if line and self.font.size(candidate)[0] > max_width:
                    yield line
                    line = word
                else:
                    line = candidate
            if line:
                yield line
            yield ''

    def handle_key(self, key):
        if key == pygame.K_RETURN:
            self.create_level(self.current_level)

    def run(self):
        self.display_surface.fill('#171322')
        width, height = self.display_surface.get_size()
        pygame.draw.rect(self.display_surface, '#29223c', (62, 56, width - 124, height - 112), border_radius=16)
        title = self.title_font.render(self.title, True, '#ffcf83')
        self.display_surface.blit(title, (104, 102))
        for index, line in enumerate(self.lines):
            if line:
                self.display_surface.blit(self.font.render(line, True, '#f3edf7'), (104, 190 + index * 38))
        self.narrator_sprites.draw(self.display_surface)
        self.narrator.update()
        hint = self.font.render('Enter: começar  |  Esc: voltar ao menu', True, '#c9b9dc')
        self.display_surface.blit(hint, (104, height - 115))
