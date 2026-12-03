import pygame

from src.model import scoreboard_file
from src.controller import board_launch
from src.view.menu_view import (
    create_settings_sliders,
    draw_menu,
    draw_scoreboard,
    draw_settings_menu,
)


CAPTION = "SNAKE - BY THE PYTHONS"


def main():
    pygame.init()

    # based on the game board
    width = 680
    height = 680

    screen = pygame.display.set_mode((width, height))

    pygame.display.set_caption(CAPTION)
    clock = pygame.time.Clock()

    current_screen = "menu"
    scores = scoreboard_file.leader_board()
    settings_sliders = create_settings_sliders(screen)

    while current_screen != "quit":
        if current_screen == "menu":
            high_score = scores[0][1] if scores else 0
            play, settings, scoreboard, quit_button = draw_menu(
                screen,
                high_score,
            )
            active_buttons = (play, settings, scoreboard, quit_button)
        elif current_screen == "settings":
            audio, skins, back = draw_settings_menu(screen, settings_sliders)
            active_buttons = (audio, skins, back)
        elif current_screen == "scoreboard":
            back = draw_scoreboard(screen, scores)
            active_buttons = (back,)

        for event in pygame.event.get():
            for button in active_buttons:
                button.handle_event(event)

            if current_screen == "settings":
                for slider in settings_sliders:
                    slider.handle_event(event)

            if event.type == pygame.QUIT:
                current_screen = "quit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if current_screen == "menu":
                    if quit_button.contains(event.pos):
                        current_screen = "quit"
                    elif play.contains(event.pos):
                        current_screen = "playing"
                        board_launch.main(screen)
                        scores = scoreboard_file.leader_board()
                        pygame.display.set_caption(CAPTION)
                        current_screen = "menu"
                    elif settings.contains(event.pos):
                        current_screen = "settings"
                    elif scoreboard.contains(event.pos):
                        scores = scoreboard_file.leader_board()
                        current_screen = "scoreboard"
                elif current_screen == "settings":
                    if back.contains(event.pos):
                        current_screen = "menu"
                elif current_screen == "scoreboard":
                    if back.contains(event.pos):
                        current_screen = "menu"

        pygame.display.flip()

        # refresh rate
        clock.tick(60)

    pygame.quit()
