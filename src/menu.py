import pygame
from src.menu_view import draw_menu, draw_settings, draw_scoreboard
from src import board_launch, scoreboard_file


CAPTION = "SNAKE - BY THE PYTHONS"


def main():
    pygame.init()

    # based on the game board
    width = 680
    height = 680

    screen = pygame.display.set_mode((width, height))

    pygame.display.set_caption(CAPTION)

    running = True
    clock = pygame.time.Clock()

    # initialise menu
    current_menu = "main"
    scores = []

    while running is True:
        if current_menu == "main":
            play, settings, scoreboard, quit_button = draw_menu(screen)
        elif current_menu == "settings":
            audio, skins, back = draw_settings(screen)
        elif current_menu == "scoreboard":
            back = draw_scoreboard(screen, scores)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if current_menu == "main":
                    if quit_button.collidepoint(event.pos):
                        running = False

                    elif play.collidepoint(event.pos):
                        board_launch.main(screen)
                        pygame.display.set_caption(CAPTION)

                    elif settings.collidepoint(event.pos):
                        current_menu = "settings"
                        break

                    elif scoreboard.collidepoint(event.pos):
                        scores = scoreboard_file.leader_board()
                        current_menu = "scoreboard"
                        break

                elif current_menu == "settings":
                    if back.collidepoint(event.pos):
                        current_menu = "main"
                        break

                elif current_menu == "scoreboard":
                    if back.collidepoint(event.pos):
                        current_menu = "main"
                        break

        pygame.display.flip()

        # refresh rate
        clock.tick(60)

    pygame.quit()
