import pygame

class Menu():
    def __init__(self, game):
        self.game = game
        self.mid_w, self.mid_h = self.game.DISPLAY_W / 2, self.game.DISPLAY_H / 2
        self.run_display = True
        self.cursor_rect = pygame.Rect(0, 0, 20, 20)
        self.offset = -300

    def draw_cursor(self):
        self.game.draw_text('*', 37, self.cursor_rect.x, self.cursor_rect.y)

    def blit_screen(self):
        self.game.window.blit(self.game.display, (0, 0))
        pygame.display.update()
        self.game.clock.tick(60)
        self.game.reset_keys()

class MainMenu(Menu):
    def __init__(self, game):
        Menu.__init__(self, game)
        self.state = "Jogar"
        self.startx, self.starty = self.mid_w, self.mid_h + 8
        self.optionsx, self.optionsy = self.mid_w, self.mid_h + 50
        self.creditsx, self.creditsy = self.mid_w, self.mid_h + 90
        self.cursor_rect.midtop = (self.startx + self.offset, self.starty)

    def display_menu(self):
        self.run_display = True
        while self.run_display:
            self.game.check_events()
            self.check_input()
            self.game.display.fill(self.game.BLACK)
            self.game.draw_text('The Decay of Boros', 70, self.game.DISPLAY_W / 2, self.game.DISPLAY_H / 2 - 90)
            self.game.draw_text("Jogar", 30, self.startx, self.starty)
            self.game.draw_text("Controles", 30, self.optionsx, self.optionsy)
            self.game.draw_text("Creditos", 30,self.creditsx, self.creditsy)
            self.draw_cursor()
            self.blit_screen()

 
    def move_cursor(self):
        if self.game.DOWN_KEY:
            if self.state == 'Jogar':
                self.cursor_rect.midtop = (self.optionsx + self.offset, self.optionsy)
                self.state = 'Opcoes'
            elif self.state == 'Opcoes':
                self.cursor_rect.midtop = (self.creditsx + self.offset, self.creditsy)
                self.state = 'Creditos'
            elif self.state == 'Creditos':
                self.cursor_rect.midtop = (self.startx + self.offset, self.starty)
                self.state = 'Jogar'
        elif self.game.UP_KEY:
            if self.state == 'Jogar':
                self.cursor_rect.midtop = (self.creditsx + self.offset, self.creditsy)
                self.state = 'Creditos'
            elif self.state == 'Opcoes':
                self.cursor_rect.midtop = (self.startx + self.offset, self.starty)
                self.state = 'Jogar'
            elif self.state == 'Creditos':
                self.cursor_rect.midtop = (self.optionsx + self.offset, self.optionsy)
                self.state = 'Opcoes'
            
    def check_input(self):
        self.move_cursor()
        if self.game.START_KEY:
            if self.state == 'Jogar':
                self.game.playing = True
            elif self.state == 'Opcoes':
                self.game.curr_menu = self.game.options
            elif self.state == 'Creditos':
                self.game.curr_menu = self.game.credits    
            self.run_display = False

class OptionsMenu(Menu):
    def display_menu(self):
        self.run_display = True
        while self.run_display:
            self.game.check_events()
            if self.game.BACK_KEY or self.game.START_KEY:
                self.game.curr_menu = self.game.main_menu
                self.run_display = False
            self.game.display.fill(self.game.BLACK)
            self.game.draw_text('Controles', 50, self.mid_w, self.mid_h - 180)
            rows = (
                'Mapa: A/D ou setas para navegar; Espaco para entrar',
                'Fase: A/D ou setas para andar; W ou Espaco para pular',
                'Segure Shift esquerdo enquanto anda para correr',
                'K para atacar; Esc para voltar ao menu',
                'Enter ou Esc para fechar esta tela',
            )
            for index, row in enumerate(rows):
                self.game.draw_text(row, 15, self.mid_w, self.mid_h - 85 + 42 * index)
            self.blit_screen()


class CreditsMenu (Menu):
    def __init__(self, game):
        Menu.__init__(self, game)
    
    def display_menu(self):
        self.run_display = True
        while self.run_display:
            self.game.check_events()
            if self.game.START_KEY or self.game.BACK_KEY:
                self.game.curr_menu = self.game.main_menu
                self.run_display = False
            self.game.display.fill(self.game.BLACK)
            self.game.draw_text('Creditos', 50, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 - 190)
            self.game.draw_text('Criado por', 30, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 - 105)
            self.game.draw_text('Murilo Goes ', 15, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 + 10 )
            self.game.draw_text('Luis Antonio de Albuquerque ', 15, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 - 50 )
            self.game.draw_text('Luis Filipe Giglio ', 15, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 - 20 )
            self.game.draw_text('Pedro Ludovico ', 15, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 + 40 )
            self.game.draw_text('Vinicius Fernandes ', 15, self.game.DISPLAY_W /2, self.game.DISPLAY_H /2 + 70 )
            
            
            self.blit_screen()