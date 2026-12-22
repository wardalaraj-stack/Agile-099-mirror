"""Shared names for the colors, font, and layout used by the Pygame UI."""

from pathlib import Path

import pygame


class Colors:
    """One named home for every color used by the game UI."""

    BACKGROUND = "#1F2440"
    MIDNIGHT_BLUE = "#2E3560"
    GRID_LINE = "#3A4373"
    MUTED_PANEL = "#6B7194"
    BODY_TEXT = "#FFF6E0"

    GOLD = "#F4D58D"
    GOLD_ACCENT = "#E0B35A"
    BUTTON = "#8EC5E8"
    BUTTON_BORDER = "#5B9BD5"

    # additional food colours
    SCORE_1_FOOD = "#F5B5CF"
    SCORE_3_FOOD = "#E64D63"
    SCORE_5_FOOD = "#A02235"

    #powerUp colors
    GHOST = "#82B4BB"
    DOUBLE = "#E3F87D"
    MINLEN = "#1EBD3B"
    MINSCR = "#059AF7"
    APPLE ="#D7C712"
    # aliasing for the menu parts so it doesnt break
    FOOD = SCORE_1_FOOD

    DANGER = "#F28B9B"
    SNAKE_BODY = "#A8E0B5"
    SNAKE_BODY_SHADOW = "#72B889"
    SNAKE_EYE = "#0F0F12"
    GAME_TEXT = "#FFFFFF"
    QUIT_TEXT = "#EBEBEB"
    GAME_BACKGROUND = "#0F0F12"
    SCOREBOARD_TITLE = BUTTON_BORDER

    SKIN_DEFAULT = SNAKE_BODY
    SKIN_GOLD = GOLD
    SKIN_BLUE = BUTTON
    SKIN_PINK = FOOD
    CREDIT_COLOR = GOLD
    SCOREBOARD_HEADER = GOLD_ACCENT

    #obstacle color
    OBSTACLE = "#000000"

    #knouckout colors
    EMPTY_HEALTH_BAR_COLOR = MUTED_PANEL
    TIMER_COLOR = GOLD
    INSTUCTIONS_FONT_COLOR = FOOD



class Fonts:
    """Creates and reuses the exact Google font used by the reference."""

    FONT_FILENAME = "PressStart2P-Regular.ttf"
    SYSTEM_FAMILY = None
    MENU_BUTTON_FONT_SIZE = 8
    MENU_HIGH_SCORE_LABEL_SIZE = 10
    MENU_HIGH_SCORE_VALUE_SIZE = 18
    MENU_TITLE_SIZE = 32
    MENU_CREDIT_SIZE = 16
    MENU_SECTION_TITLE_SIZE = 20
    
    SCOREBOARD_TITLE_FONT_SIZE = 24
    SCOREBOARD_HEADER_FONT_SIZE = 10
    SCOREBOARD_CELL_FONT_SIZE = 10
    END_SCREEN_TITLE_SIZE = 48
    END_SCREEN_SCORE_SIZE = 24
    END_SCREEN_INPUT_SIZE = 20
    GAME_HUD_SIZE = 28
    _cached_fonts = {}

    #knowckout fots sizes
    PLAYER_NAME_TEXT_SIZE = 16
    FIGHT_TEXT_SIZE = 42
    INSTUCTIONS_FONT_SIZE = 16

    @classmethod
    def get(cls, size):
        """Return a Pygame font object for one text size."""
        if size not in cls._cached_fonts:
            font_path = (
                Path(__file__).resolve().parents[2]
                / "assets"
                / "fonts"
                / cls.FONT_FILENAME
            )
            if not font_path.is_file():
                raise FileNotFoundError(f"Font file not found: {font_path}")
            cls._cached_fonts[size] = pygame.font.Font(str(font_path), size)
        return cls._cached_fonts[size]


class Layout:
    """Shared measurements so every screen uses the same spacing."""

    GRID_SIZE = 32
    BOARD_COLUMNS = 20
    BOARD_ROWS = 20
    BOARD_OFFSET_X = 20
    BOARD_OFFSET_Y = 20


    #Sidepar Gemoetry 
    GAME_SIDEBAR_WIDTH = 132
    GAME_SIDEBAR_PADDING = 14
    #GAME_BOARD_OFFSET_X =  BOARD_OFFSET_X #remove if not uncomented later
    NORMAL_GAME_WINDOW_WIDTH = BOARD_COLUMNS * GRID_SIZE + (2 * BOARD_OFFSET_X)
    GAME_WINDOW_WIDTH = ( GAME_SIDEBAR_WIDTH + BOARD_COLUMNS * GRID_SIZE + (2 * BOARD_OFFSET_X))
    GAME_WINDOW_HIGHT = BOARD_ROWS * GRID_SIZE + (2 * BOARD_OFFSET_Y)


    FOOD_INSET = 6

    POWER_BASIC = 6

    OBSTACLE_INSET = 8

    # Snake layout measurements
    SNAKE_HEAD_INSET = 6
    SNAKE_BODY_INSET = 6
    SNAKE_CELL_SHADOW_WIDTH = 2
    SNAKE_EYE_SIZE = 3
    SNAKE_EYE_EDGE_OFFSET = 3
    SNAKE_EYE_SIDE_OFFSET = 4

    # General layout measurements
    BORDER_WIDTH = 2
    PANEL_SPACING = 12

    # Menu layout measurements
    MENU_BUTTON_WIDTH = 200
    MENU_BUTTON_HEIGHT = 40
    MENU_BUTTON_GAP = 16
    MENU_BUTTON_START_Y = 390
    MENU_BOTTOM_BUTTON_Y = (
        MENU_BUTTON_START_Y
        + 3 * (MENU_BUTTON_HEIGHT + MENU_BUTTON_GAP)
    )
    
    MENU_TITLE_Y = 90
    MENU_CREDIT_Y = 136
    MENU_SNAKE_PREVIEW_X = 160
    MENU_SNAKE_PREVIEW_Y = 170
    MENU_SNAKE_PREVIEW_COLUMNS = 7
    MENU_SNAKE_PREVIEW_ROWS = 2
    MENU_PREVIEW_FOOD_X = 8.5
    MENU_PREVIEW_FOOD_Y = 0
    MENU_PREVIEW_POWERS_X = 8.5
    MENU_PREVIEW_POWERS_Y = 0
    MENU_HIGH_SCORE_LABEL_X = 36
    MENU_HIGH_SCORE_LABEL_Y = 36
    MENU_HIGH_SCORE_VALUE_Y = 56

    
    # Settings layout measurements
    MENU_SETTINGS_AUDIO_Y = 262
    MENU_SETTINGS_MUSIC_Y = 326
    MENU_SETTINGS_SOUND_Y = 378
    MENU_SETTINGS_SKINS_Y = 428
    MENU_SETTINGS_SWATCH_Y = 478
    MENU_SETTINGS_BACK_BUTTON_Y = MENU_BOTTOM_BUTTON_Y

    # Slider layout measurements
    MENU_SLIDER_WIDTH = 140
    MENU_SLIDER_HEIGHT = 32
    MENU_SLIDER_X_OFFSET = 30
    MENU_SLIDER_START_VALUE = 0.25
    MENU_SLIDER_TEXT_SIZE = 8
    MENU_SLIDER_TEXT_GAP = 12

    # Skin swatch layout measurements
    MENU_SKIN_SWATCH_SIZE = 40
    MENU_SKIN_SWATCH_GAP = 14

    # Scoreboard layout measurements
    MENU_SCOREBOARD_PLACE_X = 140
    MENU_SCOREBOARD_PLAYER_X = 340
    MENU_SCOREBOARD_SCORE_X = 540
    MENU_SCOREBOARD_TITLE_Y = 278
    MENU_SCOREBOARD_HEADER_Y = 330
    MENU_SCOREBOARD_FIRST_ROW_Y = 372
    MENU_SCOREBOARD_ROW_SPACING = 32
    MENU_SCOREBOARD_ROW_LIMIT = 5
    MENU_SCOREBOARD_BACK_BUTTON_Y = MENU_BOTTOM_BUTTON_Y

    # End screen layout measurements
    END_SCREEN_TITLE_Y = 150
    END_SCREEN_SCORE_Y = 250
    END_SCREEN_INPUT_PROMPT_Y = 330
    END_SCREEN_INPUT_Y = 400
    END_SCREEN_INPUT_INSTRUCTIONS_Y = 470
    END_SCREEN_INPUT_WIDTH = 500
    END_SCREEN_INPUT_HEIGHT = 50


    
    # Multi settings layout measurements 
    MENU_SETTINGS_MULTI_Y = 420

    MENU_MULTI_TITLE_X = 100
    MENU_MULTI_SKINS_X = 150
    MENU_MULTI_SNAKE_X = MENU_MULTI_TITLE_X + 250
    MENU_MULTI_SNAKE_CELL = 16
    MENU_MULTI_SNAKE_COLUMNS = 6
    MENU_MULTI_SNAKE_ROWS = 1
    MENU_MULTI_KEYBINDING_ROW_STEP = 44
    MENU_MULTI_KEYBINDING_SIDE_GAP = 120

    MENU_MULTI_TITLE_P1_Y = 40
    MENU_MULTI_SKINS_P1_Y = MENU_MULTI_TITLE_P1_Y + 60
    MENU_MULTI_SNAKE_P1_Y = MENU_MULTI_TITLE_P1_Y
    MENU_MULTI_KEYBINDING_P1_Y = MENU_MULTI_SKINS_P1_Y + 80


    MENU_MULTI_TITLE_P2_Y = 320
    MENU_MULTI_SKINS_P2_Y = MENU_MULTI_TITLE_P2_Y + 60
    MENU_MULTI_SNAKE_P2_Y = MENU_MULTI_TITLE_P2_Y
    MENU_MULTI_KEYBINDING_P2_Y = MENU_MULTI_SKINS_P2_Y + 80


#Play screen layout measurements
    GAP = 60
    MENU_PLAY_SCREEN_SINGLE_Y = 300
    MENU_PLAY_SCREEN_EASY_Y = 350
    MENU_PLAY_SCREEN_MULTIPLAYERS_Y = 420
    MENU_PLAY_SCREEN_MULTISETTINGS_Y = MENU_PLAY_SCREEN_MULTIPLAYERS_Y + GAP
    MENU_PLAY_SCREEN_BACK_Y = MENU_PLAY_SCREEN_MULTISETTINGS_Y + GAP
    SMALL_MENU_PLAY_SCREEN_WIDTH = 120
    MENU_PLAY_SCREEN_BUTTON_WIDTH = MENU_BUTTON_WIDTH + 50

    #knockout layout
    PLAYER_TEXT_NAME_HIGHT = 100
    HEALTH_BAR_Y = 110
    SIDE_MARGIN = 50

    FIGHT_SNAKE_SIZE_MULTIPLIER = 2.2

