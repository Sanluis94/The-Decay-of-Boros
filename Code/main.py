from os import chdir
from pathlib import Path

import pygame
from config import *
from level import Level
from game_data import levels
from overworld import Overworld
from UI import UI
from menu import *
from text import *
from UI import Screen_Text
from progress import default_path, load_progress, save_progress

class Game:
    def __init__(self, screen, progress_path=None):
        self.display_surface = screen
        self.progress_path = progress_path
        self.max_level = load_progress(progress_path, max(levels)) if progress_path is not None else 0
        self.max_health = 100
        self.cur_health = 100
        self.overworld = Overworld(self.max_level,self.max_level,self.display_surface,self.create_level,self.create_text,self.display_text)
        self.status = 'overworld'

        self.ui = UI(screen)
        self.text_over = Screen_Text(screen)

    def create_level(self,current_level):
        self.level = Level(current_level,self.display_surface,self.create_overworld,self.change_health)
        self.status = 'level'

    def create_overworld(self,current_level,new_max_level):
        if new_max_level > self.max_level:
            self.max_level = min(new_max_level, max(levels))
            if self.progress_path is not None:
                save_progress(self.progress_path, self.max_level)
        self.overworld = Overworld(current_level,self.max_level,self.display_surface,self.create_level,self.create_text,self.display_text)
        self.status = 'overworld'

    def create_text(self,current_level):
        self.text = Text(current_level,self.display_surface,self.create_level)
        self.status = 'text'

    def display_text(self):
        self.display = Text(self.display_surface)

    def change_health(self,amount):
        self.cur_health = max(0, min(self.max_health, self.cur_health + amount))

    def check_game_over(self):
        if self.cur_health <= 0:
            self.cur_health = self.max_health
            self.create_overworld(self.level.current_level, self.max_level)

    def handle_key(self, key):
        if self.status == 'overworld':
            self.overworld.handle_key(key)
        elif self.status == 'text':
            self.text.handle_key(key)

    def run(self):
        if self.status == 'overworld':
            self.overworld.run()
            index = self.overworld.current_level
            self.text_over.show_text(levels[index]['title'], index, self.max_level + 1, len(levels))
        elif self.status == 'text':
            self.text.run()
        else:
            self.level.run()
            self.ui.show_health(self.cur_health,self.max_health)
            self.check_game_over()

class menu():
    def __init__(self, window, game):
        self.game = game
        self.clock = pygame.time.Clock()
        self.running, self.playing = True, False
        self.UP_KEY, self.DOWN_KEY, self.START_KEY, self.BACK_KEY = False, False, False, False
        self.DISPLAY_W, self.DISPLAY_H = screen_width, screen_height
        self.display = pygame.Surface((self.DISPLAY_W,self.DISPLAY_H))
        self.window = window
        self.font_name = '8-BIT WONDER.TTF'
        #self.font_name = pygame.font.get_default_font()
        self.BLACK, self.WHITE = (0, 0, 0), (255, 255, 255)
        self.main_menu = MainMenu(self)
        self.options = OptionsMenu(self)
        self.credits = CreditsMenu(self)
        self.curr_menu = self.main_menu

    def game_loop(self):
        while self.playing:
            self.check_events()
            if not self.playing or self.BACK_KEY:
                self.playing = False
                self.reset_keys()
                break
            self.display.fill(self.BLACK)
            self.game.run() #A função .run() permite a execução de outras funções, neste caso a função Level
    
            pygame.display.update()#Faz com que a tela apareça
            self.clock.tick(60) #Taxa de fps (quadros por segundo)
            self.reset_keys()



    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running, self.playing = False, False
                self.curr_menu.run_display = False
                return
            if event.type == pygame.KEYDOWN:
                if self.playing and event.key != pygame.K_ESCAPE and not self.BACK_KEY:
                    self.game.handle_key(event.key)
                if event.key == pygame.K_RETURN:
                    self.START_KEY = True
                if event.key == pygame.K_ESCAPE:
                    self.BACK_KEY = True
                if event.key == pygame.K_DOWN:
                    self.DOWN_KEY = True
                if event.key == pygame.K_UP:
                    self.UP_KEY = True

    def reset_keys(self):
            self.UP_KEY, self.DOWN_KEY, self.START_KEY, self.BACK_KEY = False, False, False, False

    def draw_text(self, text, size, x, y ):
        font = pygame.font.Font(self.font_name,size)
        text_surface = font.render(text, True, self.WHITE)
        text_rect = text_surface.get_rect()
        text_rect.center = (x,y)
        self.display.blit(text_surface,text_rect)


def main():
    # The original game assets use paths relative to Code.
    chdir(Path(__file__).resolve().parent)
    pygame.init()
    try:
        screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption('The Decay of Boros')
        session = menu(screen, Game(screen, default_path()))
        while session.running:
            session.curr_menu.display_menu()
            session.game_loop()
    finally:
        pygame.quit()


if __name__ == '__main__':
    main()
