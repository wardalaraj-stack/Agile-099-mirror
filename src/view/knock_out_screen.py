import pygame


from src.model.board import Board
from src.controller import key_bindings
from src.model.snake import Snake
from src.view.board_view import BoardView
from src.view.draw_element import DrawElement
from src.view.menu_view import draw_menu_grid
from src.view.ui_style import Colors, Fonts, Layout



class KnockOutView:
    """Show the screen for two played to fight each other."""
    # this is only the UI . no logic code will be written here
    # players will compet in buttom mashing to win agens each other 
    # show preview of each player snake with its selected color
    # player one on the right side and player two on the left side 
    # have 30 seconds timer for players to fight showen on the top of th screen 
    # have a bar on top of each snake represenitng its health and will be shortend by the other player buttom mashing 
    # a big "READY! , SET! , FIGHT" will show up on the screen befoer the timer starts ONE SECOD EACH
    # small instruction line in the bottom of the screen telling players to press the up buttom as many times as they can 
    # snake preview will bounce smaller in size adn retern to normal with each press 
    
    def __init__(self, screen, clock, message="FIGHT!", audio=None):

        self.screen = screen
        self.clock = clock 
        self.message = message
        self.audio = audio
        self.p2_key = key_bindings.KeyBindings().get_key("p2","up")
        self.p1_key = key_bindings.KeyBindings().get_key("p1","up")
        self.board = Board(Layout.BOARD_COLUMNS + 500, Layout.BOARD_ROWS, Layout.GRID_SIZE)
        self.preview_element = DrawElement(screen)
        
        
    def _text(self, text, size, color, location):
        #text rendering helpper
        value = Fonts.get(size).render(str(text), True, color)
        self.screen.blit(value, value.get_rect(center=location))


    def _snake(self, location, color, direction=(1, 0) ):       # can i make the nake bounce in size if i change it here ? 
        #snake rendering helpper
        self.board.cell_size = Layout.GRID_SIZE * Layout.FIGHT_SNAKE_SIZE_MULTIPLIER
        snake = Snake(3,1, color)
        snake.set_direction(*direction)
        snake.spawnBody()
        snake_board = BoardView(self.board,offset=(location)) #BoardView(self.board, offset=(location))
        self.preview_element.draw_snake(snake_board, snake)
        

    def _draw(self, remaining_time, p1_color , p2_color, p1_health, p2_health ):
        # draw screen
        text_font_color = Colors.TIMER_COLOR
        self.screen.fill(Colors.BACKGROUND)
        
        # get windw size 
        width = self.screen.get_width()
        hight = self.screen.get_height()
        
        # draw grid 
        draw_menu_grid(self.screen)
        
        # draw timer  
        timer_text_location = (self.screen.get_width() // 2, 50)
        self._text(f"TIME: {remaining_time:02}", Fonts.SCOREBOARD_TITLE_FONT_SIZE , text_font_color , timer_text_location )
        
        # draw helth bar for each player 
        side_margin = Layout.SIDE_MARGIN
        bar_width = min(260, (width - 3 * side_margin) // 2)
        bar_hight = 20
        p2_bar_x = side_margin
        p1_bar_x = width - side_margin - bar_width
        for health, color, bar_x, label in (
            (p1_health, p1_color, p1_bar_x, "PLAYER 1"),
            (p2_health, p2_color, p2_bar_x, "PLAYER 2")):      
                # draw player name      
                self._text(
                    label,
                    Fonts.PLAYER_NAME_TEXT_SIZE,
                    Colors.APPLE,
                    (bar_x + bar_width // 2, Layout.PLAYER_TEXT_NAME_HIGHT))
                #EMPYU HELTH BAR
                pygame.draw.rect(
                    self.screen,
                    Colors.EMPTY_HEALTH_BAR_COLOR,
                    (bar_x, Layout.HEALTH_BAR_Y, bar_width, bar_hight))
                #draw cutrent health
                pygame.draw.rect(
                    self.screen,
                    color,
                    (bar_x, Layout.HEALTH_BAR_Y, bar_width * health // 100, bar_hight))

        
        # draw players snake 
        snake_center_y = hight // 2
        head_x = 3
        head_y = 1
        snake_cell_size = Layout.GRID_SIZE * Layout.FIGHT_SNAKE_SIZE_MULTIPLIER
        offset_adjustment_y = head_y * snake_cell_size + snake_cell_size // 2
        p1_direction = (-1, 0)
        p2_direction = (1, 0)

        p1_offset_adjustment_x = ((head_x - p1_direction[0]) * snake_cell_size + snake_cell_size // 2)
        p2_offset_adjustment_x = ((head_x - p2_direction[0]) * snake_cell_size + snake_cell_size // 2)
        
        self._snake(
            (p1_bar_x + bar_width // 2 - p1_offset_adjustment_x,
                snake_center_y - offset_adjustment_y),
            p1_color,
            p1_direction,
        )
        self._snake(
            (p2_bar_x + bar_width // 2 - p2_offset_adjustment_x,
                snake_center_y - offset_adjustment_y),
            p2_color,
            p2_direction,
        )

        # draw instructions 
        # show bonded key
        instuctions_location = (width //2 , hight - 50)
        
        fight_key = f" P2: {pygame.key.name(self.p2_key).upper()} | P1: {pygame.key.name(self.p1_key).upper()}" 
        self._text(f"PRESS {fight_key} AS FAST AS YOU CAN", Fonts.INSTUCTIONS_FONT_SIZE, Colors.INSTUCTIONS_FONT_COLOR, instuctions_location)     #FIGHT_KEY1 ??

        pygame.display.flip()

    def _draw_countdown(self, remaining_time, p1_color , p2_color, p1_health, p2_health ):
        countdown = ("READY!", "SET!", "FIGHT!")
        #count down loop 
        for message in countdown:
            self._draw(remaining_time, p1_color , p2_color, p1_health, p2_health) #PASS STHIS AS ARGUMENT
            self._text(message, Fonts.FIGHT_TEXT_SIZE, Colors.SCORE_5_FOOD,
                (self.screen.get_width() // 2, self.screen.get_height() // 2,))
            pygame.display.flip()
            start_contdown = pygame.time.get_ticks()
            #keep message avalibe for 1 second
            while pygame.time.get_ticks() - start_contdown < 1000:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.event.post(event)
                        return None


    def fight(self,remaining_time=30, p1_color=Colors.SCORE_3_FOOD , p2_color=Colors.SCORE_5_FOOD, p1_health= 100, p2_health= 100):
        self._draw_countdown(remaining_time, p1_color , p2_color, p1_health, p2_health)
        #gameknouck out loop
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.event.post(event)
                    return None

            self._draw(remaining_time, p1_color , p2_color, p1_health, p2_health)
            #self.clock.tick(60)        bring back if issues with time



        
    #def knock_out_screen(screen, clock, message="FIGHT!", 
    #                     audio=None, key_binding=None):
    #    # Create the screen object and run it. this is what we call outside 
    #    return KnockOutView(screen, clock, message, audio, key_binding).show()
    

class Testing:
    @staticmethod
    def run():
        pygame.init()
        screen = pygame.display.set_mode((Layout.NORMAL_GAME_WINDOW_WIDTH, 680))
        pygame.display.set_caption("Knockout Screen Test")

        view = KnockOutView(screen, pygame.time.Clock())
        view.fight()

        


if __name__ == "__main__":
    Testing.run()