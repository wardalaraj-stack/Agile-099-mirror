import pygame

# use values from figma
BACKGROUND_COLOR = (31, 36, 64)
FONT_FAMILY = None

BUTTON_FONT_SIZE = 24
BUTTON_WIDTH = 240
BUTTON_HEIGHT = 48
BUTTON_GAP = 16

BUTTON_PRIMARY_BACKGROUND_COLOR = (142, 197, 232)
BUTTON_PRIMARY_FONT_COLOR = (31, 36, 64)

BUTTON_SECONDARY_BORDER_COLOR = (142, 197, 232)
BUTTON_SECONDARY_FONT_COLOR = (142, 197, 232)
BUTTON_SECONDARY_BORDER_WIDTH = 2

SCOREBOARD_TITLE_FONT_SIZE = 24
SCOREBOARD_TITLE_FONT_COLOR = (244, 213, 141)

SCOREBOARD_CELL_FONT_SIZE = 16
SCOREBOARD_CELL_FONT_COLOR = (142, 197, 232)

# hard coded values rn
SCOREBOARD_PLACE = 140
SCOREBOARD_PLAYER = 340
SCOREBOARD_SCORE = 540

SCOREBOARD_HEADER = 120
SCOREBOARD_FIRST_ROW = 160
SCOREBOARD_ROW_SPACING = 40
SCOREBOARD_BACK_BUTTON = 560


def draw_button(screen, text, y, button_type):
    # change button rendering layout
    width = BUTTON_WIDTH
    height = BUTTON_HEIGHT

    x = (screen.get_width() - width) // 2

    button = pygame.Rect(x, y, width, height)

    # styling primary button
    if button_type == "primary":
        pygame.draw.rect(screen, BUTTON_PRIMARY_BACKGROUND_COLOR, button)
        text_color = BUTTON_PRIMARY_FONT_COLOR

    # styling secondary button
    elif button_type == "secondary":
        pygame.draw.rect(
            screen,
            BUTTON_SECONDARY_BORDER_COLOR,
            button,
            BUTTON_SECONDARY_BORDER_WIDTH
        )
        text_color = BUTTON_SECONDARY_FONT_COLOR

    font = pygame.font.Font(FONT_FAMILY, BUTTON_FONT_SIZE)

    text_surface = font.render(text, True, text_color)
    text_rect = text_surface.get_rect(center=button.center)

    screen.blit(text_surface, text_rect)

    return button


def draw_menu(screen):
    screen.fill(BACKGROUND_COLOR)

    button_count = 4

    group_height = button_count * BUTTON_HEIGHT + (button_count - 1) * BUTTON_GAP

    y = (screen.get_height() - group_height) // 2
    step = BUTTON_HEIGHT + BUTTON_GAP

    play = draw_button(screen, "PLAY", y, "primary")
    settings = draw_button(screen, "SETTINGS", y + step, "secondary")
    scoreboard = draw_button(screen, "SCOREBOARD", y + step * 2, "secondary")
    quit_button = draw_button(screen, "QUIT", y + step * 3, "secondary")

    return play, settings, scoreboard, quit_button


def draw_settings(screen):
    screen.fill(BACKGROUND_COLOR)

    button_count = 3

    group_height = button_count * BUTTON_HEIGHT + (button_count - 1) * BUTTON_GAP

    y = (screen.get_height() - group_height) // 2
    step = BUTTON_HEIGHT + BUTTON_GAP

    audio = draw_button(screen, "AUDIO", y, "secondary")
    skins = draw_button(screen, "SKINS", y + step, "secondary")
    back = draw_button(screen, "BACK TO MAIN MENU", y + step * 2, "secondary")

    return audio, skins, back


def draw_cell(screen, font, color, text, x, y):
    text_surface = font.render(str(text), True, color)
    text_rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, text_rect)


def draw_scoreboard(screen, scores):
    screen.fill(BACKGROUND_COLOR)

    title_font = pygame.font.Font(FONT_FAMILY, SCOREBOARD_TITLE_FONT_SIZE)
    cell_font = pygame.font.Font(FONT_FAMILY, SCOREBOARD_CELL_FONT_SIZE)

    draw_cell(screen, title_font, SCOREBOARD_TITLE_FONT_COLOR, "PLACE", SCOREBOARD_PLACE, SCOREBOARD_HEADER)
    draw_cell(screen, title_font, SCOREBOARD_TITLE_FONT_COLOR, "PLAYER", SCOREBOARD_PLAYER, SCOREBOARD_HEADER)
    draw_cell(screen, title_font, SCOREBOARD_TITLE_FONT_COLOR, "SCORE", SCOREBOARD_SCORE, SCOREBOARD_HEADER)

    y = SCOREBOARD_FIRST_ROW

    for rank, (name, score) in enumerate(scores, start=1):
        draw_cell(screen, cell_font, SCOREBOARD_CELL_FONT_COLOR, rank, SCOREBOARD_PLACE, y)
        draw_cell(screen, cell_font, SCOREBOARD_CELL_FONT_COLOR, name, SCOREBOARD_PLAYER, y)
        draw_cell(screen, cell_font, SCOREBOARD_CELL_FONT_COLOR, score, SCOREBOARD_SCORE, y)

        y += SCOREBOARD_ROW_SPACING

    back = draw_button(screen, "BACK TO MAIN MENU", SCOREBOARD_BACK_BUTTON, "secondary")

    return back
