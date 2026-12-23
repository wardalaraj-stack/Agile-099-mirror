from email.mime import audio

import pygame

from src.view.draw_game import DrawGame
from src.view.draw_element import DrawElement
from src.model.update_cycle import UpdateCycle
from src.controller.key_input import KeyInput
from src.model.food import Food
from src.model.collision import find_free_spot, food_collision, hits_border, snake_hits_body, softwall_warp, power_collision, hits_obstacle, head_to_head_collision
from src.model.scoreboard_file import score_storage
from src.view.end_screen_input import end_input_screen, multiplayer_end_screen
from src.view import ui_style
from src.controller.key_bindings import KeyBindings
from src.model.powerups import Powerups
from src.view.audio_manager import AudioManager
from src.model.random_obstacles import Obstacle_creation
from src.view.knock_out_screen import KnockOutView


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


def main(screen=None, selected_skin1 = None, selected_skin2 = None, key_binding= None, audio=None, hard_on=False, multiplayer_meny = False):
    if screen is None:
        pygame.init()
    #nned to add the ingame window size here 
    elif screen.get_size() != ( ui_style.Layout.GAME_WINDOW_WIDTH , ui_style.Layout.GAME_WINDOW_HIGHT):
        screen = pygame.display.set_mode((ui_style.Layout.GAME_WINDOW_WIDTH, ui_style.Layout.GAME_WINDOW_HIGHT))

    #do i need to connect the key binidng too ?? will see
    # if key_binding is None: key_binding = key_binding()   

    # loading and assigning dictionary values to sounds (not optimal for ocp)
    if audio is None:           #make sure audio doesnot crash the constructor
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
    tickrate = 60
    timer = tickrate * 15
    softwalls = True
    
    # put hard mode stuff here. obstacles is further down
    if hard_on:
        softwalls = False

    multiplayer = multiplayer_meny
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
    knockOut = KnockOutView(screen, timer)

    obstacle = Obstacle_creation()

    if selected_skin1 is not None:
        draw.players.get_player1().change_colour(selected_skin1)
    if selected_skin2 is not None:
        draw.players.get_player2().change_colour(selected_skin2)
    
    #Food Logic
    for i in range(numberOfPlayers):
        free_spot = find_free_spot(draw.get_board(), 
            draw.players.get_players()[i].get_snake().get_head(), 
            draw.players.get_players()[i].get_snake().get_body(), 
            food.getFood(), 
            powers.getPowerups(),
            obstacle.get_obstacles())
    food.newFood(free_spot[0], free_spot[1])
    update.update(update.get_interval())
    #PowerUp logic?
    if not multiplayer:
        free_spot = find_free_spot(draw.get_board(), 
            draw.players.get_player1().get_snake().get_head(), 
            draw.players.get_player1().get_snake().get_body(), 
            food.getFood(), 
            powers.getPowerups(),
            obstacle.get_obstacles())
        powers.newPowerups(free_spot[0], free_spot[1])
    if not multiplayer:
        free_spot = find_free_spot(draw.get_board(), 
            draw.players.get_player1().get_snake().get_head(), 
            draw.players.get_player1().get_snake().get_body(), 
            food.getFood(), 
            powers.getPowerups(),
            obstacle.get_obstacles())

        # spawn obstacles during hardest difficulty
        if hard_on:
            obstacle.new_obstacles(free_spot[0], free_spot[1])    


    running = True
    game_over = False
    while running and not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if screen is not None:
                    pygame.event.post(pygame.event.Event(pygame.QUIT))
                running = False
                break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    if not multiplayer:
                        game_over = True
                    break

            key_input1.set_direction(event)
            key_input2.set_direction(event)

        if not running:
            break

        draw.players.get_player1().get_snake().set_direction(*key_input1.get_direction())
        draw.players.get_player2().get_snake().set_direction(*key_input2.get_direction())
        draw.initialize_screen()
        clock.tick(tickrate)

        if multiplayer:
            if head_to_head_collision(draw.players.get_players()):
                for i in range(numberOfPlayers):
                    draw.players.get_players()[i].get_snake().set_is_alive(False)
                screen = pygame.display.set_mode(( ui_style.Layout.NORMAL_GAME_WINDOW_WIDTH , ui_style.Layout.GAME_WINDOW_HIGHT))
                knockOut._draw_countdown(timer// tickrate,
                    draw.players.get_player1().get_snake().get_color(),
                    draw.players.get_player2().get_snake().get_color(),
                    draw.players.get_player1().get_snake().get_health(),
                    draw.players.get_player2().get_snake().get_health())               
                while((draw.players.get_players()[0].get_snake().get_health() > 0 
                      and draw.players.get_players()[1].get_snake().get_health() > 0) 
                      and timer > 0):
                    knockOut.fight(timer // tickrate,
                        draw.players.get_player1().get_snake().get_color(),
                        draw.players.get_player2().get_snake().get_color(),
                        draw.players.get_player1().get_snake().get_health(),
                        draw.players.get_player2().get_snake().get_health())
                    timer -= 1
                    clock.tick(tickrate)
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            if screen is not None:
                                pygame.event.post(pygame.event.Event(pygame.QUIT))
                                running = False
                                break
                        elif event.type == pygame.KEYUP:
                            if event.key == KeyBindings().get_key("p1","up"):
                                draw.players.get_player2().get_snake().reduce_health()
                            if event .key == KeyBindings().get_key("p2","up"):
                                draw.players.get_player1().get_snake().reduce_health()
                        if  (draw.players.get_players()[0].get_snake().get_health() == 0):
                            multiplayer_end_screen(screen, clock, 2, audio=audio)
                            game_over = True
                        if  (draw.players.get_players()[1].get_snake().get_health() == 0):
                            multiplayer_end_screen(screen, clock, 1, audio=audio)
                            game_over = True                                             

                if (draw.players.get_players()[0].get_snake().get_health()
                    > draw.players.get_players()[1].get_snake().get_health()):
                    multiplayer_end_screen(screen, clock, 1, audio=audio)
                    game_over = True

                if (draw.players.get_players()[1].get_snake().get_health()
                    > draw.players.get_players()[0].get_snake().get_health()):
                    multiplayer_end_screen(screen, clock, 2, audio=audio)
                    game_over = True
                
        if update.update(10):
            for i in range(numberOfPlayers):
                draw.players.get_players()[i].get_snake().snake_update()
            #Food spawining Logic   
            draw.draw_food(food)
            draw.draw_powers(powers)
            draw.draw_obstacle(obstacle)
            if not multiplayer:
                free_spot = find_free_spot(draw.get_board(), 
                draw.players.get_player1().get_snake().get_head(), 
                draw.players.get_player1().get_snake().get_body(), 
                food.getFood(), 
                powers.getPowerups(),
                obstacle.get_obstacles())
                powers.update_possition(free_spot[0], free_spot[1])
            if not multiplayer:
                free_spot = find_free_spot(draw.get_board(), 
                    draw.players.get_player1().get_snake().get_head(), 
                    draw.players.get_player1().get_snake().get_body(), 
                    food.getFood(), 
                    powers.getPowerups(),
                    obstacle.get_obstacles())

                # only update obstacles if hard is on
                if hard_on:
                    obstacle.update_position(free_spot[0], free_spot[1])

            #updated the draw all to have the savedd keybindings too 
            draw.draw_all_but_food(score, key_binding, numberOfPlayers)                 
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

            if not powers.consumedGhostMode():  
                for i in range(numberOfPlayers):  
                    for j in range(numberOfPlayers):    
                            if snake_hits_body(draw.players.get_players()[i].get_snake().get_head(), draw.players.get_players()[j].get_snake().get_body()):                        
                                if draw.players.get_players()[i].get_snake().get_is_alive():
                                    audio.play("collision")
                                    draw.players.get_players()[i].get_snake().set_is_alive(False)
                                if not multiplayer:
                                    game_over = True
                                    break

            for i in range(numberOfPlayers):
                if hits_obstacle(draw.players.get_players()[i].get_snake().get_head(), obstacle.get_obstacles()):
                        game_over = True
                        audio.play("collision")
                        break 
                
            if game_over:
                break                   

            for i in range(numberOfPlayers):
                if food_collision(food.getFood(), draw.players.get_players()[i].get_snake().get_head()):
                    draw.players.get_players()[i].get_snake().increase_food_eaten()
                    if hard_on:
                        # Increase speed by 0.1, up to a maximum of 2.0
                        update.increase_speed(0.1, 2.0)
                    free_spot = find_free_spot(draw.get_board(), 
                        draw.players.get_players()[i].get_snake().get_head(), 
                        draw.players.get_players()[i].get_snake().get_body(), 
                        food.getFood(), 
                        powers.getPowerups(),
                        obstacle.get_obstacles())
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
        if not multiplayer:
            name = end_input_screen(draw.screen, clock, score, audio=audio)
            if name is not None:
                score_storage(name, score)

    if screen is None:
        pygame.quit()

    return score
    
if __name__ == "__main__":
    main()
