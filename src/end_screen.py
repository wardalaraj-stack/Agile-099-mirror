import pygame
from src.name_input import NameInput

"""
function should recive draw.screen, score, a message depending of the result of the game,
and if needed a name input called from Mado class for displaying it on the screen.
i.e if we collide message should be game over and name input 
"""
def end_screen(screen, score, message, name_input=None):
    name_input = NameInput()
    # background color RGB
    screen.fill((0, 0, 0))    

    # font size (could possibly be modified to display different fonts)
    # add more if needed
    font1 = pygame.font.Font(None, 80)
    font2 = pygame.font.Font(None, 40)
    font3 = pygame.font.Font(None, 35)
   
    # message state of game should be either "you win!" or "game over" (not limited to those specific options)
    state_of_game = font1.render(
        message, 
    True, (255, 255, 255)
    )
    screen.blit(
    state_of_game,
    state_of_game.get_rect(center=(screen.get_width() // 2, 170))
    )

    score_display = font2.render(
        f"Score: {score}",
        True, (255, 255, 255)
    )
    screen.blit(
    score_display, 
    score_display.get_rect(center=(screen.get_width() // 2, 270))
    )
    # actual inputs that perform the actions need to be added
    if name_input is not None: 
        if name_input.submitted:
            instructions = "Press R to play again - Press M to go to menu"
        else: 
            instructions = "Press ENTER to confirm name"


    name_display = font3.render(
        instructions, 
        True, (255, 255, 255)
    )
    screen.blit(
    name_display,
    name_display.get_rect(center=(screen.get_width() // 2, 450))
    )
    
    pygame.display.flip()

 
        
