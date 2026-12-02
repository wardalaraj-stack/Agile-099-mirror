import pygame


"""
function should recive draw.screen, score, and message depending of the result of the game
i.e if we collide message should be game over and name input 
"""
def end_screen(screen, score, message):
   
    # background color RGB
    screen.fill((0, 0, 0))    

    # font size (could possibly be modified to display different fonts)
    # add more if needed
    font_1 = pygame.font.Font(None, 80)
    font_2 = pygame.font.Font(None, 40)
    font_3 = pygame.font.Font(None, 35)
   
    # message state of game should be either "you win!" or "game over" (not limited to those specific options)
    state_of_game = font_1.render(
        message, 
    True, (255, 255, 255)
    )
    screen.blit(
    state_of_game,
    state_of_game.get_rect(center=(screen.get_width() // 2, 170))
    )

    score_display = font_2.render(
        f"Score: {score}",
        True, (255, 255, 255)
    )
    screen.blit(
    score_display, 
    score_display.get_rect(center=(screen.get_width() // 2, 270))
    )
    
    pygame.display.flip()

 
        
