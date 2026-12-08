"""Ownership of gameplay visuals"""
import pygame

from src.view.ui_style import Colors, Fonts, Layout


class DrawElement:
    """Draws visual elements without owning the game models."""

    def __init__(self, screen):
        self.screen = screen

    def draw_board(self, board_view):
        board_view.draw(self.screen)

    def draw_snake(self, board_view, snake):
        head = snake.get_head()
        body = snake.get_body()
        segments = [head] + body
        body_color = snake.get_color()

        for current, following in zip(segments, segments[1:]):
            self._draw_body_connection(board_view, current, following, body_color)
        for position in body:
            self.draw_body(board_view, position, body_color)
        self.draw_snake_head(
            board_view,
            head,
            snake.get_color(),
            snake.get_direction(),
        )

    def draw_snake_head(
        self,
        board_view,
        head_position,
        head_color,
        direction=(1, 0),
    ):
        head_rect = board_view.cell_rect(head_position).inflate(
            -2 * Layout.SNAKE_HEAD_INSET,
            -2 * Layout.SNAKE_HEAD_INSET,
        )
        pygame.draw.rect(self.screen, head_color, head_rect)
        self._draw_snake_eyes(head_rect, direction)

    def draw_body(self, board_view, position, body_color=Colors.SNAKE_BODY):
        rect = board_view.cell_rect(position).inflate(
            -2 * Layout.SNAKE_BODY_INSET,
            -2 * Layout.SNAKE_BODY_INSET,
        )
        body_color=Colors.SNAKE_BODY
        pygame.draw.rect(self.screen, body_color, rect)
        shadow_color = pygame.Color(body_color).lerp(pygame.Color("black"), 0.25)
        shadow_width = Layout.SNAKE_CELL_SHADOW_WIDTH
        pygame.draw.rect(
            self.screen,
            shadow_color,
            pygame.Rect(
                rect.left,
                rect.bottom - shadow_width,
                rect.width,
                shadow_width,
            ),
        )
        pygame.draw.rect(
            self.screen,
            shadow_color,
            pygame.Rect(
                rect.right - shadow_width,
                rect.top,
                shadow_width,
                rect.height - shadow_width,
            ),
        )

    def _draw_body_connection(self, board_view, current, following, body_color=Colors.SNAKE_BODY):
        if abs(current[0] - following[0]) + abs(
            current[1] - following[1]
        ) != 1:
            return

        current_rect = board_view.cell_rect(current).inflate(
            -2 * Layout.SNAKE_BODY_INSET,
            -2 * Layout.SNAKE_BODY_INSET,
        )
        following_rect = board_view.cell_rect(following).inflate(
            -2 * Layout.SNAKE_BODY_INSET,
            -2 * Layout.SNAKE_BODY_INSET,
        )

        if current[1] == following[1]:
            left = min(current_rect.right, following_rect.right)
            right = max(current_rect.left, following_rect.left)
            if left < right:
                connector = pygame.Rect(
                    left,
                    current_rect.top,
                    right - left,
                    current_rect.height,
                )
                pygame.draw.rect(self.screen, body_color, connector)
            return

        if current[0] == following[0]:
            top = min(current_rect.bottom, following_rect.bottom)
            bottom = max(current_rect.top, following_rect.top)
            if top < bottom:
                connector = pygame.Rect(
                    current_rect.left,
                    top,
                    current_rect.width,
                    bottom - top,
                )
                pygame.draw.rect(self.screen, body_color, connector)

    def _draw_snake_eyes(self, head_rect, direction):
        eye_size = Layout.SNAKE_EYE_SIZE
        edge_offset = Layout.SNAKE_EYE_EDGE_OFFSET
        side_offset = Layout.SNAKE_EYE_SIDE_OFFSET
        direction_x, direction_y = direction

        if direction_x:
            leading_x = (
                head_rect.right - edge_offset - eye_size
                if direction_x > 0
                else head_rect.left + edge_offset
            )
            eye_positions = (
                (leading_x, head_rect.top + side_offset),
                (leading_x, head_rect.bottom - side_offset - eye_size),
            )
        else:
            leading_y = (
                head_rect.bottom - edge_offset - eye_size
                if direction_y > 0
                else head_rect.top + edge_offset
            )
            eye_positions = (
                (head_rect.left + side_offset, leading_y),
                (head_rect.right - side_offset - eye_size, leading_y),
            )

        for position in eye_positions:
            pygame.draw.rect(
                self.screen,
                Colors.SNAKE_EYE,
                pygame.Rect(position, (eye_size, eye_size)),
            )

    def draw_food(self, board_view, food):
        inset = 2 * Layout.FOOD_INSET
        rect = board_view.cell_rect(food.getFood()).inflate(-inset, -inset)
        pygame.draw.ellipse(self.screen, Colors.FOOD, rect)

    def draw_score(self, score, position):
        font = pygame.font.Font(Fonts.SYSTEM_FAMILY, Fonts.GAME_HUD_SIZE)
        score_display = font.render(
            f"Score: {score}",
            True,
            Colors.GAME_TEXT,
        )
        self.screen.blit(score_display, position)

    def draw_quit_message(self, position):
        font = pygame.font.Font(Fonts.SYSTEM_FAMILY, Fonts.GAME_HUD_SIZE)
        quit_message = font.render(
            "ESC: quit",
            True,
            Colors.QUIT_TEXT,
        )
        self.screen.blit(quit_message, position)
