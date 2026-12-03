import pygame

from src.draw_game import DrawGame
from src.update_cycle import UpdateCycle
from src.key_input import KeyInput
from src.food import Food
from src.food_drawing import FoodDrawing
from src.collision import find_free_spot, food_collision, hits_border, snake_hits_itself
from src.scoreboard_file import score_storage, leader_board


def main(screen=None):
    if screen is None:
        pygame.init()

    score = 0

    pygame.display.set_caption("Snake - Board demo")
    clock = pygame.time.Clock()

    key_input = KeyInput()
    update = UpdateCycle()
    draw = DrawGame(screen)

    #Food Logic
    free_spot = find_free_spot(draw.get_board(), draw.snake.get_head(), draw.snake.get_body())
    food = Food(free_spot[0], free_spot[1])
    update.update(update.get_interval())

    running = True
    gameOver = False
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

            key_input.set_direction(event)

        if not running:
            break

        draw.snake.set_direction(*key_input.get_direction())
        draw.initialize_screen()
        clock.tick(60)

        if(update.update(10)):

            draw.snake.snake_update()
            #Food spawining Logic
            FoodDrawing.draw_food(draw.screen, draw.board_view, food)
            draw.draw_all_but_food(score)
            pygame.display.flip()

            """all collision calls"""
            if hits_border(draw.snake.get_head(), draw.get_board()):# Stop the game if the snake hits the map border
                if not gameOver:
                    playerName = str(input('Enter your name > '))
                    score_storage(playerName, score)
                    #leaderboard()
                    gameOver = True
                    UpdateCycle(1)

            if(snake_hits_itself(draw.snake.get_head(),draw.snake.get_body())):
                UpdateCycle(1)
            if(food_collision(food.getFood(), draw.snake.get_head())):
                draw.snake.increase_food_eaten()
                free_spot = find_free_spot(draw.get_board(), draw.snake.get_head(), draw.snake.get_body())
                food.newFood(free_spot[0], free_spot[1])
                score += 5

    if screen is None:
        pygame.quit()

    return score

if __name__ == "__main__":
    main()
