import pygame

from src.view.menu_view import draw_menu_grid
from src.view.ui_style import Colors, Fonts, Layout


class NameInput:
    # initialize an empty player name and set the input limits
    def __init__(self, max_length=20):
        self.text = ""
        self.max_length = max_length
        self.submitted = False
    # add characters without exceeding the maximum name length
    def add_text(self, text):
        if not self.submitted:
            self.text = (self.text + text)[:self.max_length]
    # remove the last character from the name
    def backspace(self):
        if not self.submitted:
            self.text = self.text[:-1]
    # validate the name and prevent multiple submissions
    def submit(self):
        name = self.text.strip()

        if self.submitted or not name:
            return None

        self.submitted = True
        return name
    # handle keyboard events for the name input
    def handle_event(self, event):
        # add typed characters to the name
        if event.type == pygame.TEXTINPUT:
            self.add_text(event.text)

        elif event.type == pygame.KEYDOWN:
            # delete the last character
            if event.key == pygame.K_BACKSPACE:
                self.backspace()
            # confirm and return the player name
            elif event.key == pygame.K_RETURN:
                return self.submit()

        return None
    

def end_input_screen(screen, clock, score, message="Game Over", audio=None):
    """Show the result and collect a player name, or None when skipped."""
    # Originally end_screen() from end_screen.py

    screen.fill(Colors.BACKGROUND)
    draw_menu_grid(screen)

    title_font = Fonts.get(Fonts.END_SCREEN_TITLE_SIZE)
    score_font = Fonts.get(Fonts.END_SCREEN_SCORE_SIZE)
    title = title_font.render(message.upper(), True, Colors.DANGER)
    screen.blit(
        title,
        title.get_rect(
            center=(screen.get_width() // 2, Layout.END_SCREEN_TITLE_Y)
        ),
    )
    score_display = score_font.render(
        f"SCORE: {score}",
        True,
        Colors.GOLD,
    )
    screen.blit(
        score_display,
        score_display.get_rect(
            center=(screen.get_width() // 2, Layout.END_SCREEN_SCORE_Y)
        ),
    )
    pygame.display.flip()
    if audio is not None:
        audio.play("end_screen")
        
    player = NameInput()
    font = Fonts.get(Fonts.END_SCREEN_INPUT_SIZE)
    center_x = screen.get_width() // 2

    prompt = font.render("Enter your name:", True, Colors.BODY_TEXT)
    screen.blit(
        prompt,
        prompt.get_rect(
            center=(center_x, Layout.END_SCREEN_INPUT_PROMPT_Y)
        ),
    )

    input_box = pygame.Rect(
        0,
        0,
        Layout.END_SCREEN_INPUT_WIDTH,
        Layout.END_SCREEN_INPUT_HEIGHT,
    )
    input_box.center = (center_x, Layout.END_SCREEN_INPUT_Y)

    instructions = font.render(
        "ENTER: Save | ESC: Skip",
        True,
        Colors.BUTTON,
    )
    screen.blit(
        instructions,
        instructions.get_rect(
            center=(center_x, Layout.END_SCREEN_INPUT_INSTRUCTIONS_Y)
        ),
    )

    pygame.key.start_text_input()
    name = None
    waiting = True

    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.event.post(pygame.event.Event(pygame.QUIT))
                waiting = False
                break

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                waiting = False
                break

            name = player.handle_event(event)
            if name is not None:
                waiting = False
                break

        if waiting:
            pygame.draw.rect(screen, Colors.MIDNIGHT_BLUE, input_box)
            pygame.draw.rect(
                screen,
                Colors.BUTTON,
                input_box,
                Layout.BORDER_WIDTH,
            )
            text = font.render(player.text, True, Colors.BODY_TEXT)
            screen.blit(text, text.get_rect(center=input_box.center))
            pygame.display.flip()
            clock.tick(60)

    pygame.key.stop_text_input()
    return name


def multiplayer_end_screen(screen, clock, winner, audio=None):

    # Choose the result message.
    if winner == 1:
        message = "PLAYER 1 WINS!"

    elif winner == 2:
        message = "PLAYER 2 WINS!"

    elif winner == 0:
        message = "DRAW!"

    else:
        return

    # Draw the background.
    screen.fill(Colors.BACKGROUND)
    draw_menu_grid(screen)

    # Get the fonts.
    title_font = Fonts.get(36)
    font = Fonts.get(Fonts.END_SCREEN_SCORE_SIZE)

    # Find the center of the screen.
    center_x = screen.get_width() // 2

    # Draw the result.
    title = title_font.render(message, True, Colors.GOLD)

    title_position = title.get_rect(
        center=(center_x, Layout.END_SCREEN_TITLE_Y)
    )

    screen.blit(title, title_position)

    # Draw the instructions.
    instructions = font.render(
        "ENTER OR ESC: BACK", True, Colors.BUTTON
    )

    instructions_position = instructions.get_rect(
        center=(center_x, Layout.END_SCREEN_INPUT_INSTRUCTIONS_Y)
    )

    screen.blit(instructions, instructions_position)

    # Show everything on the screen.
    pygame.display.flip()
    if audio is not None:
        audio.play("end_screen")

    # Wait for the player.
    while True:

        for event in pygame.event.get():

            # Close the game window.
            if event.type == pygame.QUIT:
                pygame.event.post(pygame.event.Event(pygame.QUIT))
                return

            # Check keyboard input.
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return

                if event.key == pygame.K_ESCAPE:
                    return

        clock.tick(60)

