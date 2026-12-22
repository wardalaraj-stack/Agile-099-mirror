import pygame
from src.model.board import Board
from src.view.board_view import BoardView
from src.view.draw_element import DrawElement
from src.model.collision import random_position
from src.view.ui_style import Colors, Layout
from src.controller.player_house import PlayerHouse
from src.model.random_obstacles import Obstacle_creation

class DrawGame:

    def __init__(self, screen=None):
        self.board = Board(
            width=Layout.BOARD_COLUMNS,
            height=Layout.BOARD_ROWS,
            cell_size=Layout.GRID_SIZE,
        )
        self.board_view = BoardView(
            self.board,
            offset=(Layout.BOARD_OFFSET_X, Layout.BOARD_OFFSET_Y),
            background=Colors.BACKGROUND,
            grid_color=Colors.GRID_LINE,
        )
        self.random_spot = random_position(self.board)
        #self.snake = Snake(self.random_spot[0], self.random_spot[1])
        self.players = PlayerHouse()
        self.players.add_players(self.random_spot[0], self.random_spot[1],{
            pygame.K_UP: (0,-1),
            pygame.K_DOWN: (0,1),
            pygame.K_LEFT: (-1,0),
            pygame.K_RIGHT: (1,0),
        }, Colors.SKIN_DEFAULT)
        self.random_spot = random_position(self.board)
        self.players.add_players(self.random_spot[0], self.random_spot[1],{
            pygame.K_w: (0,-1),
            pygame.K_s: (0,1),
            pygame.K_a: (-1,0),
            pygame.K_d: (1,0),
        }, Colors.SKIN_BLUE)

        # use existing window instead of creating its own
        if screen is None:
            #updated to match the full game layout instead of hard codded 
            self.screen = pygame.display.set_mode((
                Layout.GAME_WINDOW_WIDTH,
                Layout.GAME_WINDOW_HIGHT
            ))
        else:
            self.screen = screen
        self.elements = DrawElement(self.screen)

    def get_board(self):
        return self.board

    def initialize_screen(self):
        self.screen.fill(Colors.BACKGROUND)
        self.elements.draw_board(self.board_view)

    def draw_snake(self, numberOfSnakes):
        """Draw the entire snake."""
        for i in range(numberOfSnakes):
            self.elements.draw_snake(self.board_view, self.players.get_players()[i].get_snake())

    def draw_snake_head(
        self,
        surface,
        board_view,
        head_position,
        head_color,
        direction=(1, 0),
    ):
        """Preserve the existing helper through DrawElement."""
        if surface is not self.screen:
            DrawElement(surface).draw_snake_head(
                board_view,
                head_position,
                head_color,
                direction,
            )
            return
        self.elements.draw_snake_head(
            board_view,
            head_position,
            head_color,
            direction,
        )

    def draw_body(self, surface, view, position):
        """Preserve the existing helper through DrawElement."""
        if surface is not self.screen:
            DrawElement(surface).draw_body(view, position)
            return
        self.elements.draw_body(view, position)

    def draw_food(self, food):
        # added food color as an argument here
        self.elements.draw_food(self.board_view, food, food.getColor())

    def draw_powers(self, powers):
        self.elements.draw_powers(self.board_view, powers)
    
    def draw_obstacle(self, obstacle):
        self.elements.draw_obstacle(self.board_view, obstacle, obstacle.get_color())

    def draw_score_display(self, score):
        self.elements.draw_score(
            score,
            (20, self.board_view.pixel_size[1] - 640),
        )

    
    def draw_all_but_food(self, score, key_binding, numberOfSnakes):
        """calls all draw functions that need to be updated when the snake moves"""
        self.draw_snake(numberOfSnakes)
        #added the sidpanal and argumanet for keyinput
        self.elements.draw_sidepannal(score, key_binding, self.board_view)
