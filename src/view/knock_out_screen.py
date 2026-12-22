import pygame


from src.model.board import Board
from src.controller import key_bindings
from src.model.snake import Snake
from src.view.board_view import BoardView
from src.view.draw_element import DrawElement
from src.view.menu_view import draw_menu_grid
from src.view.ui_style import Colors, Fonts, Layout


FIGHT_SECONDS = 30
HEALTH = [100,100]      #FOR BOTH PLAYERS
#TIMER_TEXT_LOCATION =                  comeback for me 
PLAYER_NAME_TEXT_SIZE = 12
FIGHT_TEXT_SIZE = 42
PLAYER_NAME_HIGHT = 100
EMPTY_HEALTH_BAR_COLOR = Colors.MUTED_PANEL
CURRENT_HEALTH_BAR_COLOR = Colors.GOLD
HEALTH_BAR_Y = 110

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
    
    def __init__(self, screen, clock, message="FIGHT!", audio=None, key_binding=None):

        self.screen = screen
        self.clock = clock 
        self.message = message
        self.audio = audio
        self.health = HEALTH
        if key_binding is not None:
            self.p2_key = key_bindings.key_bindings.get_key("p2","up")
            self.p1_key = key_bindings.key_bindings.get_key("p1","up")
        self.board = Board(Layout.BOARD_COLUMNS, Layout.BOARD_ROWS, Layout.GRID_SIZE)
        self.fight_seconds = FIGHT_SECONDS
        
    def _text(self, text, size, color, location):
        #text rendering helpper
        value = Fonts.get(size).render(str(text), True, color)
        self.screen.blit(value, value.get_rect(center=location))


    def _snake(self, location,  color ):       # can i make the nake bounce in size if i change it here ? 
        #snake rendering helpper
        self.board.cell_size = Layout.GRID_SIZE
        snake = Snake(3,1, color)
        self.element.draw_snake = DrawElement.draw_snake(BoardView(self.board, offset=(location)), snake)
        

    def _draw(self, remaining_time, text_font_color, p1_color , p2_color,  ):
        # draw screen
        self.screen.fill(Colors.BACKGROUND)
        
        # get windw size 
        width = Layout.GAME_WINDOW_WIDTH
        hight = Layout.GAME_WINDOW_HIGHT
        
        # draw grid 
        draw_menu_grid(self.screen)
        
        # draw timer 
        timer_text_location = (width//2, 50) 
        self._text(f"TIME: {remaining_time:02}", Fonts.SCOREBOARD_TITLE_FONT_SIZE , text_font_color , timer_text_location )
        
        # draw helth bar for each player 
        bar_width = min(260, width //3) 
        bar_hight = 20
        for health, color, location_X , label in (
            (self.health[0], p1_color, width - bar_width -50 , "PLAYER 1"),
            (self.health[1], p2_color , 50 , "PLAYER 2" )
        ):      
                # draw player name      
                self._text(label, PLAYER_NAME_TEXT_SIZE , Colors.APPLE, ((location_X + bar_width) //2, PLAYER_NAME_HIGHT))
                #EMPYU HELTH BAR
                pygame.draw.rect(self.screen, EMPTY_HEALTH_BAR_COLOR , (location_X, HEALTH_BAR_Y, bar_width, bar_hight))
                #draw cutrent health
                pygame.draw.rect(self.screen, CURRENT_HEALTH_BAR_COLOR, (location_X, HEALTH_BAR_Y, bar_width*health//100 ,bar_hight))

        
        # draw players snake 
        self._snake((width - 80, hight // 2),p1_color)
        self._snake((80, hight // 2), p2_color)

        # draw instructions 
        # show bonded key
        instuctions_location = (width //2 , hight - 50)
        fight_key = f"P1: {self.p1_key.upper()} | P2: {self.p2_key.upper()} " 
        self._text(f"PRESS {fight_key} AS FAST AS YOU CAN", Fonts.MENU_CREDIT_SIZE, text_font_color, instuctions_location)     #FIGHT_KEY1 ??

        pygame.display.flip()


    def fight(self):
        countdown = ("READY!", "SET!", "FIGHT!")
        #count down loop 
        for message in countdown:
            self._text(message, FIGHT_TEXT_SIZE, Colors.GOLD, 
                       (Layout.GAME_WINDOW_WIDTH //2 , Layout.GAME_WINDOW_HIGHT //2))
            pygame.display.flip()
            start_contdown = pygame.time.get_ticks()
            #keep message avalibe for 1 second
            while pygame.time.get_ticks() - start_contdown < 1000:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.event.post(event)
                        return None
                #self.clock.tick(60)

        start_fight = 15 * 1000
        
        remaining = max(0, self.fight_seconds)
        
        while (self.health[0] > 0 or self.health[1] > 0 )and remaining > 0:
            remaining -= 1
            self._draw(remaining, Colors.GAME_TEXT, Colors.GOLD, Colors.APPLE )
            #calocalate how many seconds remain.
        
                #add the wining logic here 
                
        #now = pygame.time.get_ticks()
        
        #self.clock.tick(60)


        
    def knock_out_screen(screen, clock, message="FIGHT!", 
                         audio=None, key_binding=None):
        # Create the screen object and run it. this is what we call outside 
        return KnockOutView(screen, clock, message, audio, key_binding).show()
    

class Testing:
    @staticmethod
    def run():
        pygame.init()
        screen = pygame.display.set_mode((640, 680))
        pygame.display.set_caption("Knockout Screen Test")

        view = KnockOutView(screen, pygame.time.Clock())
        view.fight()

        pygame.quit()


if __name__ == "__main__":
    Testing.run()