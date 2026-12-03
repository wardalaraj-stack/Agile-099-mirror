import pygame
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
    
    # Display the name input and return the confirmed player name
def get_player_name(screen, clock):

    # Prepare the name input object and font
    player = NameInput()
    font = pygame.font.Font(None, 36)
    center_x = screen.get_width() // 2

    # Display the name input prompt
    prompt = font.render(
        "Enter your name:", True, (255, 255, 255)
    )
    screen.blit(
        prompt, prompt.get_rect(center=(center_x, 350))
    )

    # Create and position the input box
    input_box = pygame.Rect(0, 0, 500, 50)
    input_box.center = (center_x, 400)

    # Display instructions for saving or skipping
    instructions = font.render(
        "ENTER: Save | ESC: Skip", True, (255, 255, 255)
    )
    screen.blit(
        instructions,
        instructions.get_rect(center=(center_x, 460))
    )

    # Enable text input and wait for the player
    pygame.key.start_text_input()
    waiting = True
    name = None

    while waiting:
        for event in pygame.event.get():

            # Allow the player to close the window
            if event.type == pygame.QUIT:
                pygame.event.post(pygame.event.Event(pygame.QUIT))
                waiting = False
                break

            # Allow the player to skip saving
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    waiting = False
                    break

            # Handle typing, deleting and submitting
            name = player.handle_event(event)

            # Stop waiting when a valid name is submitted
            if name is not None:
                waiting = False
                break

        # Update the input box with the current name
        if waiting:
            pygame.draw.rect(screen, (0, 0, 0), input_box)
            pygame.draw.rect(screen, (255, 255, 255), input_box, 2)

            text = font.render(player.text, True, (255, 255, 255))
            screen.blit(
                text, text.get_rect(center=input_box.center)
            )

            # Refresh the screen and limit CPU usage
            pygame.display.flip()
            clock.tick(60)

    # Disable text input and return the result
    pygame.key.stop_text_input()

    return name