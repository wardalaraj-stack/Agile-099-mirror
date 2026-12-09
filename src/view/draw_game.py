import pygame
from src.model.snake import Snake
from src.model.board import Board
from src.view.board_view import BoardView
from src.view.draw_element import DrawElement
from src.model.collision import random_position
from src.view.ui_style import Colors, Layout
from src.controller.player import Player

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
        self.player1 = Player(self.random_spot[0], self.random_spot[1],{
            pygame.K_UP: (0,-1),
            pygame.K_DOWN: (0,1),
            pygame.K_LEFT: (-1,0),
            pygame.K_RIGHT: (1,0),
        }, Colors.SNAKE_BODY)

        # use existing window instead of creating its own
        if screen is None:
            self.screen = pygame.display.set_mode((
                self.board_view.pixel_size[0] + 40,
                self.board_view.pixel_size[1] + 40,
            ))
        else:
            self.screen = screen
        self.elements = DrawElement(self.screen)

    def get_board(self):
        return self.board

    def get_snake(self):
        return self.player1.get_snake()

    def initialize_screen(self):
        self.screen.fill(Colors.BACKGROUND)
        self.elements.draw_board(self.board_view)

    def draw_snake(self):
        """Draw the entire snake."""
        self.elements.draw_snake(self.board_view, self.player1.get_snake())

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
        self.elements.draw_food(self.board_view, food)

    def draw_score_display(self, score):
        self.elements.draw_score(
            score,
            (20, self.board_view.pixel_size[1] - 640),
        )

    def draw_quit_message(self):
        self.elements.draw_quit_message(
            (20, self.board_view.pixel_size[1] + 27),
        )

    def draw_all_but_food(self, score):
        """calls all draw functions that need to be updated when the snake moves"""
        self.draw_snake()
        self.draw_quit_message()
        self.draw_score_display(score)
