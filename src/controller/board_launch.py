from email.mime import audio

import pygame

from src.view.draw_game import DrawGame
from src.view.draw_element import DrawElement
from src.model.update_cycle import UpdateCycle
from src.controller.key_input import KeyInput
from src.model.food import Food
from src.model.collision import find_free_spot, food_collision, hits_border, snake_hits_itself, softwall_warp, power_collision, snake_hits_other_snake
from src.model.scoreboard_file import score_storage
from src.view.end_screen_input import end_input_screen
from src.view import ui_style
from src.controller.key_bindings import key_bindings
from src.model.powerups import Powerups
from src.view.audio_manager import AudioManager



def draw_snake_head(
    surface,
    board_view,
    head_position,
    head_color,
    direction=(1, 0),
):
    DrawElement(surface).draw_snake_head(
        board_view,
        head_position,
        head_color,
        direction,
    )


def draw_body(surface, board_view, position):
    DrawElement(surface).draw_body(board_view, position)


def main(screen=None, selected_skin = None, key_binding= None):
    if screen is None:
        pygame.init()
    #nned to add the ingame window size here 
    elif screen.get_size() != ( ui_style.Layout.GAME_WINDOW_WIDTH , ui_style.Layout.GAME_WINDOW_HIGHT):
        screen = pygame.display.set_mode((ui_style.Layout.GAME_WINDOW_WIDTH, ui_style.Layout.GAME_WINDOW_HIGHT))

    #do i need to connect the key binidng too ?? will see
    # if key_binding is None: key_binding = key_binding()   

    # loading and assigning dictionary values to sounds (not optimal for ocp)
    audio = AudioManager()

    audio.load_sound("double_lenght_powerup", "assets/sounds/double_lenght_powerup.wav")
    audio.load_sound("ghost_snake_powerup", "assets/sounds/ghost_snake_powerup.wav")
    audio.load_sound("golden_apple_powerup", "assets/sounds/golden_apple_powerup.wav")
    audio.load_sound("minus_length_debuff", "assets/sounds/minus_length_debuff.wav")
    audio.load_sound("minus_score_debuff", "assets/sounds/minus_score_debuff.wav")    
    # Load food consumption sound.
    audio.load_sound("food", "assets/sounds/food.wav")
    audio.load_sound("collision", "assets/sounds/collision.wav")
    audio.load_sound("end_screen", "assets/sounds/end_screen.wav")
    powerup_sounds = {
        0: "golden_apple_powerup",
        1: "ghost_snake_powerup",
        2: "minus_score_debuff",
        3: "minus_length_debuff",
        4: "double_lenght_powerup",
    }

    
    score = 0
    softwalls = True
    multiplayer = False
    if multiplayer:
        numberOfPlayers = 2
    if not multiplayer:
        numberOfPlayers = 1

    pygame.display.set_caption("Snake - Board demo")
    clock = pygame.time.Clock()

    key_input1 = KeyInput(key_binding, "p1")
    key_input2 = KeyInput(key_binding, "p2")
    update = UpdateCycle()
    draw = DrawGame(screen)
    food = Food()
    powers = Powerups()
    for i in range(numberOfPlayers):
        if selected_skin is not None:
            draw.players.get_players()[i].change_colour(selected_skin)
    
    #Food Logic
    for i in range(numberOfPlayers):
        free_spot = find_free_spot(draw.get_board(), 
                                   draw.players.get_players()[i].get_snake().get_head(), 
                                   draw.players.get_players()[i].get_snake().get_body(), 
                                   food.getFood(), 
                                   powers.getPowerups())
    food.newFood(free_spot[0], free_spot[1])
    update.update(update.get_interval())
    #PowerUp logic?
    if not multiplayer:
        free_spot = find_free_spot(draw.get_board(), 
                                   draw.players.get_player1().get_snake().get_head(), 
                                   draw.players.get_player1().get_snake().get_body(), 
                                   food.getFood(), 
                                   powers.getPowerups())
        powers.newPowerups(free_spot[0], free_spot[1])


    running = True
    game_over = False
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if screen is not None:
                    pygame.event.post(pygame.event.Event(pygame.QUIT))
                running = False
                break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    break

            key_input1.set_direction(event)

        if not running:
            break

        draw.players.get_player1().get_snake().set_direction(*key_input1.get_direction())
        draw.players.get_player2().get_snake().set_direction(*key_input2.get_direction())
        draw.initialize_screen()
        clock.tick(60)
        
        if update.update(10):
         
            draw.players.get_player1().get_snake().snake_update()
            #Food spawining Logic   
            draw.draw_food(food)
            draw.draw_powers(powers)
            if not multiplayer:
                free_spot = find_free_spot(draw.get_board(), 
                                               draw.players.get_player1().get_snake().get_head(), 
                                               draw.players.get_player1().get_snake().get_body(), 
                                               food.getFood(), 
                                               powers.getPowerups())
                powers.update_possition(free_spot[0], free_spot[1])
            #updated the draw all to have the savedd keybindings too 
            draw.draw_all_but_food(score, key_binding)                 
            pygame.display.flip()
            
            """all collision calls"""
            for i in range(numberOfPlayers):
                if hits_border(draw.players.get_players()[i].get_snake().get_head(), draw.get_board()):
                    if softwalls:
                        temp_snakehead = softwall_warp(draw.players.get_players()[i].get_snake().get_head(),
                                      draw.players.get_players()[i].get_snake().get_direction(),
                                      ui_style.Layout.BOARD_COLUMNS, ui_style.Layout.BOARD_ROWS)
                        draw.players.get_players()[i].get_snake().set_head(temp_snakehead[0], temp_snakehead[1])
                    if not softwalls:
                        game_over = True
                        audio.play("collision")
                        break

            if multiplayer:
                hitOtherSnake = snake_hits_other_snake(draw.players.get_players())
                if hitOtherSnake != None:
                    draw.players.get_players()[hitOtherSnake].get_snake().set_is_alive(False)
                    audio.play("collision")

            if not powers.consumedGhostMode() or not multiplayer:        
                if snake_hits_itself(draw.players.get_player1().get_snake().get_head(), draw.players.get_player1().get_snake().get_body()):
                    game_over = True
                    audio.play("collision")
                    break


            for i in range(numberOfPlayers):
                if food_collision(food.getFood(), draw.players.get_players()[i].get_snake().get_head()):
                    draw.players.get_players()[i].get_snake().increase_food_eaten()
                    free_spot = find_free_spot(draw.get_board(), 
                                   draw.players.get_players()[i].get_snake().get_head(), 
                                   draw.players.get_players()[i].get_snake().get_body(), 
                                   food.getFood(), 
                                   powers.getPowerups())
                    # changed score logic here for fetching from food instead
                    if not multiplayer:
                        score += food.getScore()
                    food.newFood(free_spot[0], free_spot[1])
                    # Play sound when the snake eats food.
                    audio.play("food")
            if not multiplayer:
                if power_collision(powers.getPowerups(), draw.players.get_player1().get_snake().get_head()):
                    audio.play(powerup_sounds[powers.powerIndex])
                    powers.activePower(True)
                    powers.newPowerups(-100,-100)
                if powers.consumedGoldenApple():
                    score += 50
                if powers.consumedMinusScore():
                    score -=10
                if powers.consumedMinusLen():
                    draw.players.get_player1().get_snake().cut_snake_in_half()
                if powers.consumedDoubleLen():                
                    draw.players.get_player1().get_snake().double_lenght()          

                
                
    if game_over:
        screen = pygame.display.set_mode(( ui_style.Layout.NORMAL_GAME_WINDOW_WIDTH , ui_style.Layout.GAME_WINDOW_HIGHT))
        name = end_input_screen(draw.screen, clock, score, audio=audio)
        if name is not None:
            score_storage(name, score)

    if screen is None:
        pygame.quit()

    return score
    
if __name__ == "__main__":
    main()
