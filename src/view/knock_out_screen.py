import pygame


from src.model.board import Board
from src.controller import key_bindings
from src.model.snake import Snake
from src.view.board_view import BoardView
from src.view.draw_element import DrawElement
from src.view.menu_view import draw_menu_grid
from src.view.ui_style import Colors, Fonts, Layout


FIGHT_SECONDS = 30
HEALTH = [100,100]      #FOR BOTH PLAYERS


class KnockOutView:
    """Show the screen for two played to fight each other."""
    # this is only the UI . no logic code will be written here
    # players will compet in buttom mashing to win agens each other 
    # show preview of each player snake with its selected color
    # player one on the right side and player two on the left side 
    # have 30 seconds timer for players to fight showen on the top of th screen 
    # have a bar on top of each snake represenitng its health and will be shortend by the other player buttom mashing 
    # a big "READY! , SET! , FIGHT" will show up on the screen befoer the timer starts ONE SECOD EACH
    # small instruction line in the bottom of the screen telling players to press the up buttom as many times as they can 
    # snake preview will bounce smaller in size adn retern to normal with each press 
    
    def __init__(self, screen, clock, message="FIGHT!", audio=None):

        self.screen = screen
        self.clock = clock 
        self.message = message
        self.audio = audio
        self.health = HEALTH
        self.p1_key = key_bindings.get_key("p1","up") if key_bindings else key_bindings = key_bindings
        self.p2_key = key_bindings.get_key("p2","up") if key_bindings else key_bindings = key_bindings
        self.board = Board(Layout.BOARD_COLUMNS, Layout.BOARD_ROWS, Layout.GRID_SIZE)
        
    def _text(self, text, size, color, location):
        #text rendering helpper
        value = Fonts.get(size).render(str(text), True, color)
        self.screen.blit(value, value.get_rect(location))


    def _snake(self, color ):       # can i make the nake bounce in size if i change it here ? 
        #snake rendering helpper
        self.board.cell_size = Layout.GRID_SIZE
        snake = Snake(3,1, color)
        self.element.draw_snake = DrawElement.draw_snake(self.board, snake)
        

    def _draw():
        pass

    def fight():
        pass

    def knock_out_screen():
        pass
