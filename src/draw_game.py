import pygame
from src.snake import Snake
from src.board import Board
from src.board_view import BoardView
from src.collision import random_position

class DrawGame:

    def __init__(self, screen=None):
        self.SNAKE_HEAD_INSET = 6
        self.MARKER_COLOR = (36, 91, 149)
        self.MARKER_INSET = 6

        self.font = pygame.font.Font(None, 28)

        self.board = Board(width=20, height=20, cell_size=32)

        self.board_view = BoardView(self.board, offset=(20, 20))
        self.random_spot = random_position(self.board)
        self.snake = Snake(self.random_spot[0], self.random_spot[1])

        # use existing window instead of creating its own
        if screen is None:
            self.screen = pygame.display.set_mode((
                self.board_view.pixel_size[0] + 40,
                self.board_view.pixel_size[1] + 40,
            ))
        else:
            self.screen = screen

    def get_board(self):
        return self.board

    def get_snake(self):
        return self.snake

    def initialize_screen(self):
        self.screen.fill((15, 15, 18))
        self.board_view.draw(self.screen)

    def draw_snake(self):
        """draws the entire snake"""
        for i in range(len(self.snake.get_body())):
            self.draw_body(self.screen, self.board_view, (self.snake.get_body()[i]))

            # Render the snake's head
        self.draw_snake_head(self.screen, self.board_view, self.snake.get_head(), self.snake.get_color())

    def draw_snake_head(self, surface, board_view, head_position, head_color):
        """draws the snake head"""
        head_rect = board_view.cell_rect(head_position).inflate(
            -2 * self.SNAKE_HEAD_INSET,
            -2 * self.SNAKE_HEAD_INSET
        )
        pygame.draw.ellipse(surface, head_color, head_rect)

    def draw_body(self, surface, view, position):
        """draws the snake body"""
        rect = view.cell_rect(position).inflate(-2 * self.MARKER_INSET, -2 * self.MARKER_INSET)
        pygame.draw.ellipse(surface, self.MARKER_COLOR, rect)

    def draw_score_display(self, score):
        """displays score"""
        score_display = self.font.render(
            f"Score: {score}",
            True, (255, 255, 255)
        )
        self.screen.blit(score_display, (20, self.board_view.pixel_size[1] - 640))

    def draw_quit_message(self):
        """displays the quit message"""
        quit_message = self.font.render(
            "ESC: quit",
            True, (235, 235, 235)
        )
        self.screen.blit(quit_message, (20, self.board_view.pixel_size[1] + 27))

    def draw_all_but_food(self, score):
        """calls all draw functions that need to be updated when the snake moves"""
        self.draw_snake()
        self.draw_quit_message()
        self.draw_score_display(score)
