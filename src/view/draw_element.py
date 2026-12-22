"""Ownership of gameplay visuals"""
import pygame

from src.view.ui_style import Colors, Fonts, Layout
from src.model.powerups import Powerups
from src.model.random_obstacles import Obstacle_creation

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
    
    # added food_color as a parameter here
    def draw_food(self, board_view, food, food_color, rect=None):          #modified to draw food without the game board
        if rect is None:
            inset = 2 * Layout.FOOD_INSET
            rect = board_view.cell_rect(food.getFood()).inflate(-inset, -inset)
            # added argument for food color here
        pygame.draw.ellipse(self.screen, food_color, rect)

    def draw_powers(self, board_view, powers):
        inset = 2 * Layout.POWER_BASIC
        rect = board_view.cell_rect(powers.getPowerups()).inflate(-inset, -inset)
        if powers.getColor() == Colors.APPLE:
            pygame.draw.ellipse(self.screen, powers.getColor(), rect)
        else:
            pygame.draw.rect(self.screen, powers.getColor(), rect) 

    def draw_obstacle(self, board_view, obstacle, obstacle_color):
        inset = 2 * Layout.OBSTACLE_INSET
        rect = board_view.cell_rect(obstacle.get_obstacles()).inflate(-inset, -inset)
        pygame.draw.rect(self.screen, obstacle_color, rect)               


    def draw_sidepannal (self, score, key_binding,board_view):
        pannal_width = Layout.GAME_SIDEBAR_WIDTH
        pannal_x = Layout.GRID_SIZE * Layout.BOARD_OFFSET_X + (2 * Layout.GAME_SIDEBAR_PADDING)
        #pygame.draw.rect(self.screen, Colors.GAME_BACKGROUND, 
        #                 pygame.Rect(pannal_x,0, pannal_width, self.screen.get_height() ))
        lines = [(f"SCORE: {score}", Colors.CREDIT_COLOR)]

        if key_binding is not None:
            for player, color in (("p1", Colors.SNAKE_BODY), ("p2", Colors.SKIN_BLUE)):
                lines.append((player, color))
                for diriction in ("up", "down", "left","right"):
                    key = key_binding.get_key(player, diriction)
                    name = "-" if key is None else pygame.key.name(key)
                    lines.append((f"{diriction}: {name}", Colors.SNAKE_BODY))
                lines.append(("", Colors.GOLD))
        lines.append(("ESQ : QUIT", Colors.QUIT_TEXT))

        font = Fonts.get(Fonts.MENU_BUTTON_FONT_SIZE)
        for index, (text, color) in enumerate(lines):
            self.screen.blit(font.render(text, True, color),
                             (pannal_x + 4, 21 + (index * 16)))
        food_types = (
            (Colors.SCORE_1_FOOD, 1),
            (Colors.SCORE_3_FOOD, 3),
            (Colors.SCORE_5_FOOD, 5)
        )
        food_y = 200 + len(lines)*16
        for index, ( food_color, points ) in enumerate(food_types):
            y = food_y +  index*18
            self.draw_food(None,None,food_color, pygame.Rect(pannal_x + 4, y , 12 , 12))
            self.screen.blit(font.render(f"+{points} POINTS", True, Colors.QUIT_TEXT), 
                             (pannal_x + 22, y+2))
        power_up_types = (
            (Colors.APPLE, "+50 SCORE"),
            (Colors.GHOST, "GHOST"),
            (Colors.MINSCR, "-10 SCORE"),
            (Colors.MINLEN, "-HALF LEN"),
            (Colors.DOUBLE, "2X LENGTH"),
        )
        power_up_y = food_y + len(food_types) * 18 + 18
        inset = 2 * Layout.POWER_BASIC
        
        for index, (power_color, description) in enumerate(power_up_types):
            y = power_up_y + index * 18
            rect = board_view.cell_rect((pannal_x + 22, y +2 ))
            if index == 0 :
                pygame.draw.ellipse(self.screen, power_color,pygame.Rect(pannal_x + 4, y + 2, 12 , 12))
            else:
                pygame.draw.rect(self.screen, power_color, pygame.Rect(pannal_x + 4, y + 2, 12 , 12))   
                
            self.screen.blit(
                font.render(description, True, Colors.QUIT_TEXT),
                (pannal_x + 22, y + 2),
            )
