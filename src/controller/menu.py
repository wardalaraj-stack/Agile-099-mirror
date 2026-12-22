import pygame

from src.view.ui_style import Colors
from src.model import scoreboard_file
from src.controller import board_launch
from src.controller.key_bindings import key_bindings
from src.view.audio_manager import AudioManager
from src.view.menu_view import (
    create_settings_sliders,
    draw_menu,
    draw_scoreboard,
    draw_settings_menu,
    draw_snake_preview,
    draw_multi_settings,
    draw_play_screen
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
    audio = AudioManager()
    
    #connecting sliders to sfx volum
    settings_sliders = create_settings_sliders(screen)
    music_slider, sound_slider = settings_sliders
    audio.set_music_volume(music_slider.value)
    audio.set_volume(sound_slider.value)
    
    audio.load_music("background_music", "assets/sounds/background_music.mp3")
    audio.play_music("background_music")

    current_screen = "menu"
    scores = scoreboard_file.leader_board()

    # Set different default colors for both players.
    selected_skin_p1 = Colors.SKIN_DEFAULT
    selected_skin_p2 = Colors.SKIN_BLUE
    key_binding = key_bindings()
    waiting = None
    unbound_key_message = ""
    
    """This is an absoulut nightmear !!!! we need to fis this nested things"""
    while current_screen != "quit":
        if current_screen == "menu":
            high_score = scores[0][1] if scores else 0
            play, settings, scoreboard, quit_button = draw_menu(
                screen,
                high_score,
            )
            active_buttons = (play, settings, scoreboard, quit_button)
        elif current_screen == "settings":
                buttons = draw_settings_menu(screen, settings_sliders)
                multi, back = buttons[1:]
                active_buttons = buttons

        elif current_screen == "scoreboard":
            back = draw_scoreboard(screen, scores)
            active_buttons = (back,)

        elif current_screen == "multi_settings":
            save, back, p1_boxes, p2_boxes, swatch1, swatch2 = draw_multi_settings(screen, key_binding, unbound_key_message, selected_skin_p1, selected_skin_p2)
            active_buttons = (back, save)

        #play screen
        elif current_screen == "play screen":
            buttons = draw_play_screen(screen)
            # changed diff to difficult
            single, easy, difficult, p2, multisetting,back = buttons[0:]
            active_buttons = buttons

        for event in pygame.event.get():
            for button in active_buttons:
                button.handle_event(event)

            if current_screen == "settings":
                if music_slider.handle_event(event):
                    audio.set_music_volume(music_slider.value)
                if sound_slider.handle_event(event):
                    audio.set_volume(sound_slider.value)

            if event.type == pygame.QUIT:
                current_screen = "quit"

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if current_screen == "menu":
                    if quit_button.contains(event.pos):
                        current_screen = "quit"
                    
                    elif play.contains(event.pos):
                        current_screen = "play screen"
                        #current_screen = "playing"
                        #board_launch.main(screen, selected_skin_p1, key_binding)
                        #scores = scoreboard_file.leader_board()
                        #pygame.display.set_caption(CAPTION)
                        #current_screen = "menu"

                    elif settings.contains(event.pos):
                        current_screen = "settings"

                    elif scoreboard.contains(event.pos):
                        scores = scoreboard_file.leader_board()
                        current_screen = "scoreboard"

                elif current_screen == "settings":
                    if back.contains(event.pos):
                        current_screen = "menu"
                    elif multi.contains(event.pos):
                        current_screen = "multi_settings" 
                        
                elif current_screen == "multi_settings":
                    if back.contains(event.pos):
                        waiting = None
                        current_screen = "settings"
                    elif save.contains(event.pos):
                        if not key_binding.has_unbound_key():
                            key_binding.save()
                    
                    elif event.button == 1:

                        # Check the color for player 1.
                        for swatch, color in swatch1:
                            if swatch.collidepoint(event.pos):
                                if color != selected_skin_p2:
                                    selected_skin_p1 = color
                                break

                        # Check the color for player 2.
                        for swatch, color in swatch2:
                            if swatch.collidepoint(event.pos):
                                if color != selected_skin_p1:
                                    selected_skin_p2 = color
                                break

                        # Check the keybinding boxes.
                        for box, player, direction in p1_boxes + p2_boxes:
                            if box.contains(event.pos):
                                waiting = (player, direction)

                elif current_screen == "scoreboard":
                    if back.contains(event.pos):
                        current_screen = "menu"

                elif current_screen == "play screen":
                    if back.contains(event.pos):
                        current_screen = "menu"
                    elif multisetting.contains(event.pos):
                        current_screen = "multi_settings"

                    # difficulty: normal
                    elif easy.contains(event.pos):
                        current_screen = "playing"
                        board_launch.main(screen, selected_skin_p1, selected_skin_p2, key_binding, audio)
                        scores = scoreboard_file.leader_board()
                        pygame.display.set_caption(CAPTION)
                        current_screen = "play screen"

                    # difficulty: hard
                    elif difficult.contains(event.pos):
                        hard_on = True
                        current_screen = "playing"
                        board_launch.main(screen, selected_skin_p1, selected_skin_p2, key_binding, audio, hard_on)
                        scores = scoreboard_file.leader_board()
                        pygame.display.set_caption(CAPTION)
                        current_screen = "play screen"

                    # multiplayer
                    elif p2.contains(event.pos):
                        hard_on = False
                        multiplayer = True
                        current_screen = "playing"
                        board_launch.main(screen, selected_skin_p1, selected_skin_p2, key_binding, audio, hard_on , multiplayer)
                        scores = scoreboard_file.leader_board()
                        pygame.display.set_caption(CAPTION)
                        current_screen = "play screen"

            elif event.type == pygame.KEYDOWN and waiting != None:
                player, direction = waiting
                free_key = key_binding.set_key(player, direction, event.key)
                if free_key != None:
                    free_player, free_direction = free_key
                    unbound_key_message = f"Now {free_player.upper()} {free_direction.upper()} is unbound, \n \nHOW are you gonna play?"
                    
                else: 
                    unbound_key_message = ""
                waiting = None

        pygame.display.flip()

        # refresh rate
        clock.tick(60)

    pygame.quit()
