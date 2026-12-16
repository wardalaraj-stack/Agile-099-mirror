"""Pygame menu drawing helpers."""

import pygame

import src.view.ui_style as ui_style
from src.model.board import Board
from src.view.board_view import BoardView
from src.view.draw_element import DrawElement
from src.model.food import Food
from src.model.snake import Snake
from src.model.powerups import Powerups
from src.view.ui_widgets import Button, Slider



def draw_menu_grid(screen):
    """Draw the gameplay grid behind the menu."""
    board = Board(
        width=ui_style.Layout.BOARD_COLUMNS,
        height=ui_style.Layout.BOARD_ROWS,
        cell_size=ui_style.Layout.GRID_SIZE,
    )
    board_view = BoardView(
        board,
        offset=(
            ui_style.Layout.BOARD_OFFSET_X,
            ui_style.Layout.BOARD_OFFSET_Y,
        ),
        background=ui_style.Colors.BACKGROUND,
        grid_color=ui_style.Colors.GRID_LINE,
    )
    DrawElement(screen).draw_board(board_view)
    return board_view


def draw_high_score(screen, high_score):
    """Draw the saved high score in the menu's top-left corner."""
    label_font = ui_style.Fonts.get(
        ui_style.Fonts.MENU_HIGH_SCORE_LABEL_SIZE
    )
    score_font = ui_style.Fonts.get(
        ui_style.Fonts.MENU_HIGH_SCORE_VALUE_SIZE
    )

    label = label_font.render("HIGH SCORE", True, ui_style.Colors.BUTTON)             # color label for the high score section 
    score = score_font.render(str(high_score), True, ui_style.Colors.GOLD)     # color for the high score value

    screen.blit(
        label,
        (
            ui_style.Layout.MENU_HIGH_SCORE_LABEL_X,
            ui_style.Layout.MENU_HIGH_SCORE_LABEL_Y,
        ),
    )
    screen.blit(
        score,
        (
            ui_style.Layout.MENU_HIGH_SCORE_LABEL_X,
            ui_style.Layout.MENU_HIGH_SCORE_VALUE_Y,
        ),
    )


def draw_game_title(screen):
    """Draw the game name and creator credit over the grid."""
    title_font_size = ui_style.Fonts.get(ui_style.Fonts.MENU_TITLE_SIZE)
    credit_font_size = ui_style.Fonts.get(ui_style.Fonts.MENU_CREDIT_SIZE)
    center_x = screen.get_width() // 2

    title = title_font_size.render("SNAKE", True, ui_style.Colors.CREDIT_COLOR)
    credit = credit_font_size.render(
        "BY THE PYTHONS",
        True,
        ui_style.Colors.SKIN_PINK,
    )
    screen.blit(
        title,
        title.get_rect(center=(center_x, ui_style.Layout.MENU_TITLE_Y)),
    )
    screen.blit(
        credit,
        credit.get_rect(center=(center_x, ui_style.Layout.MENU_CREDIT_Y)),
    )


def draw_snake_preview(screen, selected_skin = None):
    """Draw a small reference-style snake using the gameplay renderer."""
    board = Board(
        width=ui_style.Layout.MENU_SNAKE_PREVIEW_COLUMNS,
        height=ui_style.Layout.MENU_SNAKE_PREVIEW_ROWS,
        cell_size=ui_style.Layout.GRID_SIZE,
    )
    board_view = BoardView(
        board,
        offset=(
            ui_style.Layout.MENU_SNAKE_PREVIEW_X,
            ui_style.Layout.MENU_SNAKE_PREVIEW_Y,
        ),
        background=ui_style.Colors.BACKGROUND,
        grid_color=ui_style.Colors.GRID_LINE,
    )
    head_column = ui_style.Layout.MENU_SNAKE_PREVIEW_COLUMNS - 1
    turn_column = head_column - 2
    body_positions = [
        (head_column - 1, 0),
        (turn_column, 0),
    ]
    body_positions.extend(
        (turn_column, row)
        for row in range(
            1,
            ui_style.Layout.MENU_SNAKE_PREVIEW_ROWS,
        )
    )
    body_positions.extend(
        (
            column,
            ui_style.Layout.MENU_SNAKE_PREVIEW_ROWS - 1,
        )
        for column in range(turn_column - 1, 0, -1)
    )

    snake = Snake(head_column, 0, ui_style.Colors.SNAKE_BODY)
    if selected_skin is not None:
        snake.set_colour(selected_skin)
    for index, position in enumerate(body_positions):
        snake.set_body(index, *position)

    elements = DrawElement(screen)
    elements.draw_snake(board_view, snake)
    elements.draw_powers(board_view, 
        Powerups(
            ui_style.Layout.MENU_PREVIEW_POWERS_X,
            ui_style.Layout.MENU_PREVIEW_POWERS_Y
        )                 
    )

    elements.draw_food(
        board_view,
        Food(
            ui_style.Layout.MENU_PREVIEW_FOOD_X,
            ui_style.Layout.MENU_PREVIEW_FOOD_Y,
        ),
        # using legacy default for preview
        ui_style.Colors.FOOD
    )
    return board_view, snake


def draw_branded_background(screen):
    """Draw the shared grid and branding."""
    screen.fill(ui_style.Colors.BACKGROUND)
    board_view = draw_menu_grid(screen)
    draw_game_title(screen)
    return board_view

def draw_branded_background_multi(screen):
    """Draw the shared grid and branding without the title and snake for the multisetting window."""
    screen.fill(ui_style.Colors.BACKGROUND)
    board_view = draw_menu_grid(screen)
    #draw_game_title(screen)
    return board_view

def draw_section_heading(
    screen,
    text,
    y,
    font_size=ui_style.Fonts.MENU_SECTION_TITLE_SIZE,
    color=ui_style.Colors.GOLD,
):
    """Draw centered gold text used to introduce a menu section."""
    font = ui_style.Fonts.get(font_size)
    heading = font.render(text, True, color)
    screen.blit(
        heading,
        heading.get_rect(center=(screen.get_width() // 2, y)),
    )


def draw_menu(screen, high_score=0):
    """Draw the main menu and return its four clickable targets."""
    draw_branded_background(screen)
    draw_high_score(screen, high_score)
    y = ui_style.Layout.MENU_BUTTON_START_Y
    step = ui_style.Layout.MENU_BUTTON_HEIGHT + ui_style.Layout.MENU_BUTTON_GAP

    x = (screen.get_width() - ui_style.Layout.MENU_BUTTON_WIDTH) // 2
    buttons = (
        Button("PLAY", (x, y, ui_style.Layout.MENU_BUTTON_WIDTH, ui_style.Layout.MENU_BUTTON_HEIGHT),
               font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE),
        Button("SETTINGS", (x, y + step, ui_style.Layout.MENU_BUTTON_WIDTH, ui_style.Layout.MENU_BUTTON_HEIGHT),
               font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE),
        Button("SCOREBOARD", (x, y + step * 2, ui_style.Layout.MENU_BUTTON_WIDTH, ui_style.Layout.MENU_BUTTON_HEIGHT),
               font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE),
        Button("QUIT", (x, ui_style.Layout.MENU_BOTTOM_BUTTON_Y, ui_style.Layout.MENU_BUTTON_WIDTH, ui_style.Layout.MENU_BUTTON_HEIGHT),
               font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE),
    )
    for button in buttons:
        button.draw(screen)
    draw_snake_preview(screen)
    return buttons



def draw_settings_menu(screen, sliders=None):
    """Draw the branded settings layout and return the section/back targets."""
    draw_branded_background(screen)
    center_x = screen.get_width() // 2
    section_width = ui_style.Layout.MENU_BUTTON_WIDTH
    section_height = ui_style.Layout.MENU_BUTTON_HEIGHT
    x = center_x - section_width // 2

    if sliders is None:
        sliders = create_settings_sliders(screen)
    music, sounds = sliders
    
    
    buttons = (
        Button(
            "AUDIO",
            (
                x,
                ui_style.Layout.MENU_SETTINGS_AUDIO_Y,
                section_width,
                section_height,
            ),
            font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
            hover_enabled=False,
        ),
        
        Button(
            "MULTI SETTINGS",
            (
                center_x - ui_style.Layout.MENU_BUTTON_WIDTH // 2,
                ui_style.Layout.MENU_SETTINGS_MULTI_Y,
                ui_style.Layout.MENU_BUTTON_WIDTH,
                ui_style.Layout.MENU_BUTTON_HEIGHT,
            ),
            font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
            hover_enabled=True,

        ),
        Button(
            "BACK TO MAIN MENU",
            (
                center_x - ui_style.Layout.MENU_BUTTON_WIDTH // 2,
                ui_style.Layout.MENU_SETTINGS_BACK_BUTTON_Y,
                ui_style.Layout.MENU_BUTTON_WIDTH,
                ui_style.Layout.MENU_BUTTON_HEIGHT,
            ),
            font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
        ),
    )
    for button in buttons:
        button.draw(screen)

    music.draw(screen)
    sounds.draw(screen)

    return buttons

def skin_swatches(screen, positionY):

    center_x = screen.get_width() // 2

    skin_colors = (
        ui_style.Colors.SKIN_DEFAULT,
        ui_style.Colors.SKIN_GOLD,
        ui_style.Colors.SKIN_PINK,
        ui_style.Colors.SKIN_BLUE,
    )
    swatch_size = ui_style.Layout.MENU_SKIN_SWATCH_SIZE
    swatch_gap = ui_style.Layout.MENU_SKIN_SWATCH_GAP
    swatches_width = (
        len(skin_colors) * swatch_size
        + (len(skin_colors) - 1) * swatch_gap
    )
    swatch_x = center_x - swatches_width // 2
    swatches = []        
    for index, color in enumerate(skin_colors):
        swatch = pygame.Rect(
            swatch_x + index * (swatch_size + swatch_gap),
            positionY,
            swatch_size,
            swatch_size,
        )
        swatches.append((swatch, color))
        pygame.draw.rect(screen, color, swatch)
        pygame.draw.rect(
            screen,
            ui_style.Colors.BUTTON_BORDER,
            swatch,
            ui_style.Layout.BORDER_WIDTH,
        )
   
    return  swatches

def create_settings_sliders(
    screen,
    music_width=ui_style.Layout.MENU_SLIDER_WIDTH,
    sounds_width=ui_style.Layout.MENU_SLIDER_WIDTH,
):
    """Create persistent slider controls sized for the supplied screen."""
    center_x = screen.get_width() // 2
    music_x = (
        center_x
        - music_width // 2
        + ui_style.Layout.MENU_SLIDER_X_OFFSET
    )
    sounds_x = (
        center_x
        - sounds_width // 2
        + ui_style.Layout.MENU_SLIDER_X_OFFSET
    )
    return (
        Slider(
            "MUSIC ",
            (
                music_x,
                ui_style.Layout.MENU_SETTINGS_MUSIC_Y,
                music_width,
                ui_style.Layout.MENU_SLIDER_HEIGHT,
            ),
            value=ui_style.Layout.MENU_SLIDER_START_VALUE,
        ),
        Slider(
            "SOUNDS",
            (
                sounds_x,
                ui_style.Layout.MENU_SETTINGS_SOUND_Y,
                sounds_width,
                ui_style.Layout.MENU_SLIDER_HEIGHT,
            ),
            value=ui_style.Layout.MENU_SLIDER_START_VALUE,
        ),
    )


def draw_cell(screen, font, color, text, x, y):
    text_surface = font.render(str(text), True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, text_rect)


def draw_scoreboard(screen, scores):
    """Draw the branded saved-score table and return its back button."""
    draw_branded_background(screen)
    header_font = ui_style.Fonts.get(ui_style.Fonts.SCOREBOARD_HEADER_FONT_SIZE)
    cell_font = ui_style.Fonts.get(ui_style.Fonts.SCOREBOARD_CELL_FONT_SIZE)

    draw_section_heading(
        screen,
        "HIGH SCORE",
        ui_style.Layout.MENU_SCOREBOARD_TITLE_Y,
        ui_style.Fonts.SCOREBOARD_TITLE_FONT_SIZE,
        ui_style.Colors.SCOREBOARD_TITLE,
    )

    draw_cell(
        screen,
        header_font,
        ui_style.Colors.SCOREBOARD_HEADER,
        "RANK",
        ui_style.Layout.MENU_SCOREBOARD_PLACE_X,
        ui_style.Layout.MENU_SCOREBOARD_HEADER_Y,
    )
    draw_cell(
        screen,
        header_font,
        ui_style.Colors.SCOREBOARD_HEADER,
        "NAME",
        ui_style.Layout.MENU_SCOREBOARD_PLAYER_X,
        ui_style.Layout.MENU_SCOREBOARD_HEADER_Y,
    )
    draw_cell(
        screen,
        header_font,
        ui_style.Colors.SCOREBOARD_HEADER,
        "SCORE",
        ui_style.Layout.MENU_SCOREBOARD_SCORE_X,
        ui_style.Layout.MENU_SCOREBOARD_HEADER_Y,
    )

    y = ui_style.Layout.MENU_SCOREBOARD_FIRST_ROW_Y
    for rank, (name, score) in enumerate(
        scores[:ui_style.Layout.MENU_SCOREBOARD_ROW_LIMIT],
        start=1,
    ):
        draw_cell(
            screen,
            cell_font,
            ui_style.Colors.GAME_TEXT,
            rank,
            ui_style.Layout.MENU_SCOREBOARD_PLACE_X,
            y,
        )
        draw_cell(
            screen,
            cell_font,
            ui_style.Colors.GAME_TEXT,
            name,
            ui_style.Layout.MENU_SCOREBOARD_PLAYER_X,
            y,
        )
        draw_cell(
            screen,
            cell_font,
            ui_style.Colors.GAME_TEXT,
            score,
            ui_style.Layout.MENU_SCOREBOARD_SCORE_X,
            y,
        )
        y += ui_style.Layout.MENU_SCOREBOARD_ROW_SPACING

    x = (screen.get_width() - ui_style.Layout.MENU_BUTTON_WIDTH) // 2
    back = Button(
        "BACK TO MAIN MENU",
        (x, ui_style.Layout.MENU_SCOREBOARD_BACK_BUTTON_Y, ui_style.Layout.MENU_BUTTON_WIDTH, ui_style.Layout.MENU_BUTTON_HEIGHT),
        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
    )
    back.draw(screen)
    draw_snake_preview(screen)
    return back


#Multiplayers settings
def draw_multi_settings(screen, binding_keys,error_message, p1_skin=None, p2_skin=None):
    draw_branded_background_multi(screen)
    center_x = screen.get_width()  // 2

    save = Button(
        "SAVE",
        (
            (screen.get_width() - ui_style.Layout.MENU_BUTTON_WIDTH) // 2 + 200,
            ui_style.Layout.MENU_SETTINGS_BACK_BUTTON_Y + 50,
            ui_style.Layout.MENU_BUTTON_WIDTH,
            ui_style.Layout.MENU_BUTTON_HEIGHT,
        ),
        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
    )

    back = Button(
        "BACK TO SETTINGS",
        (
            (screen.get_width() - ui_style.Layout.MENU_BUTTON_WIDTH) // 3,
            ui_style.Layout.MENU_SETTINGS_BACK_BUTTON_Y + 50,
            ui_style.Layout.MENU_BUTTON_WIDTH,
            ui_style.Layout.MENU_BUTTON_HEIGHT,
        ),
        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
    )
    save.draw(screen)
    back.draw(screen)
    
    #draw_snake_preview(screen, selected_skin)
    draw_player_snake(screen, p1_skin, ui_style.Layout.MENU_MULTI_SNAKE_X, ui_style.Layout.MENU_MULTI_SNAKE_P1_Y)
    draw_player_snake(screen, p2_skin, ui_style.Layout.MENU_MULTI_SNAKE_X, ui_style.Layout.MENU_MULTI_SNAKE_P2_Y)

    draw_player_heading(screen, 1,  ui_style.Layout.MENU_MULTI_TITLE_P1_Y)
    draw_player_heading(screen, 2,  ui_style.Layout.MENU_MULTI_TITLE_P2_Y)
        
    p1_boxes = draw_keybinding_section(screen, binding_keys, "p1", ui_style.Layout.MENU_MULTI_KEYBINDING_P1_Y)
    p2_boxes = draw_keybinding_section(screen, binding_keys, "p2", ui_style.Layout.MENU_MULTI_KEYBINDING_P2_Y)
    
    p1_switch = skin_swatches(screen, ui_style.Layout.MENU_MULTI_SKINS_P1_Y)
    p2_switch = skin_swatches(screen, ui_style.Layout.MENU_MULTI_SKINS_P2_Y)
    unbound_error_message(screen, error_message)
    return save, back, p1_boxes, p2_boxes, p1_switch, p2_switch




# draw the heading for the players section (player number and a snake)
def draw_player_heading(screen, player_number, position):
    Button(
        "Player " + str(player_number),
        (
            ui_style.Layout.MENU_MULTI_TITLE_X,
            position,
            ui_style.Layout.MENU_BUTTON_WIDTH,
            ui_style.Layout.MENU_BUTTON_HEIGHT,
            ),
            font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
            hover_enabled=False,

        ).draw(screen)

def draw_player_snake(screen, color, x, y):
    board = Board(
            width=ui_style.Layout.MENU_SNAKE_PREVIEW_COLUMNS,
            height=ui_style.Layout.MENU_SNAKE_PREVIEW_ROWS,
            cell_size=ui_style.Layout.GRID_SIZE,
        )
    board_view = BoardView(
            board,
            offset=(x, y),
            background=ui_style.Colors.BACKGROUND,
            grid_color=ui_style.Colors.GRID_LINE,
        )
    head_column = ui_style.Layout.MENU_SNAKE_PREVIEW_COLUMNS - 1
    snake = Snake(head_column, 0, ui_style.Colors.SNAKE_BODY)
    if color is not None:
        snake.set_colour(color)
    for index in range(ui_style.Layout.MENU_MULTI_SNAKE_COLUMNS - 1):
        snake.set_body(index, head_column - 1 - index, 0)

    DrawElement(screen).draw_snake(board_view, snake)

def key_label(key):
    if key is None:
        return "....."
    name = pygame.key.name(key)
    if name in ("up", "down", "left", "right"):
        return "Arrow " + name
    return name.upper()

#create the keybinding boxes for the 2 players
def keybinding_box(screen, y):
    center_x = screen.get_width() // 2
    w = ui_style.Layout.MENU_SLIDER_WIDTH
    h = ui_style.Layout.MENU_SLIDER_HEIGHT
    step = ui_style.Layout.MENU_MULTI_KEYBINDING_ROW_STEP
    side = ui_style.Layout.MENU_MULTI_KEYBINDING_SIDE_GAP
    return {
        "up": pygame.Rect(center_x - w // 2, y, w, h),
        "left": pygame.Rect(center_x - side - w, y + step, w, h),
        "right": pygame.Rect(center_x + side, y + step, w, h),
        "down": pygame.Rect(center_x - w // 2, y + step * 2, w, h),
    }

#Draw the keybinding labels for the 2 players
def draw_keybinding_labels(screen, text, box):
    font = ui_style.Fonts.get(ui_style.Fonts.SCOREBOARD_CELL_FONT_SIZE)
    label = font.render(text, True, ui_style.Colors.GOLD)
    screen.blit(
        label,
        label.get_rect(
            midright=(
                box.left - ui_style.Layout.PANEL_SPACING,
                box.centery,
            )
        ),
    )

#draw the key binding section merging the empty boxes with the labels
def draw_keybinding_section(screen, binding, player, position):
    key_boxes = [] 
    for direction, boxes in keybinding_box(screen, position).items():
        inbox_text = key_label(binding.get_key(player, direction))
        box = Button(
            inbox_text,
            boxes,
            font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
        )
        box.draw(screen)
        draw_keybinding_labels(screen, direction.upper() + ": ", boxes)
        key_boxes.append((box, player, direction))
    return key_boxes

#show the unbound key error message
def unbound_error_message(screen, text):
   font =  ui_style.Fonts.get(ui_style.Fonts.SCOREBOARD_CELL_FONT_SIZE)
   color = ui_style.Colors.DANGER
   draw_cell(screen, font, color, text, 120,150)

   #Create the play screen
def draw_play_screen(screen):
       draw_branded_background(screen)
       draw_snake_preview(screen)

       center_x = (screen.get_width() - ui_style.Layout.MENU_PLAY_SCREEN_BUTTON_WIDTH) // 2
       buttons= (
           Button(
               "SINGLE PLAYER",
               (
                   center_x,
                           ui_style.Layout.MENU_PLAY_SCREEN_SINGLE_Y,
                           ui_style.Layout.MENU_PLAY_SCREEN_BUTTON_WIDTH,
                           ui_style.Layout.MENU_BUTTON_HEIGHT,
                       ),
                       font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
                        hover_enabled=False,

                  ),
            Button(
                "EASY",
                (
                    center_x,
                            ui_style.Layout.MENU_PLAY_SCREEN_EASY_Y,
                            ui_style.Layout.SMALL_MENU_PLAY_SCREEN_WIDTH,
                            ui_style.Layout.MENU_BUTTON_HEIGHT,
                        ),
                        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
                
                ),
            Button(
                "DIFFICULT",
                (
                    center_x + 130,
                            ui_style.Layout.MENU_PLAY_SCREEN_EASY_Y,
                            ui_style.Layout.SMALL_MENU_PLAY_SCREEN_WIDTH,
                            ui_style.Layout.MENU_BUTTON_HEIGHT,
                        ),
                        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
                
                ),
            Button(
                "MULTI PLAYERS",
                (
                    center_x,
                            ui_style.Layout.MENU_PLAY_SCREEN_MULTIPLAYERS_Y,
                            ui_style.Layout.MENU_PLAY_SCREEN_BUTTON_WIDTH,
                            ui_style.Layout.MENU_BUTTON_HEIGHT,
                        ),
                        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
                
                ),
            Button(
                "MULTI SETTINGS",
                (
                    center_x,
                            ui_style.Layout.MENU_PLAY_SCREEN_MULTISETTINGS_Y,
                            ui_style.Layout.MENU_PLAY_SCREEN_BUTTON_WIDTH,
                            ui_style.Layout.MENU_BUTTON_HEIGHT,
                        ),
                        font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
                
                ),
            Button(
                "BACK TO MAIN MENU",
                (
                    center_x,
                    ui_style.Layout.MENU_PLAY_SCREEN_BACK_Y,
                    ui_style.Layout.MENU_PLAY_SCREEN_BUTTON_WIDTH,
                    ui_style.Layout.MENU_BUTTON_HEIGHT,
                ),
                font_size=ui_style.Fonts.MENU_BUTTON_FONT_SIZE,
            )
       )
       for button in buttons:
           button.draw(screen)

       return buttons
