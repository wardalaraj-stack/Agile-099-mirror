import pygame
class NameInput:
    def __init__(self, max_length=20):
        self.text = ""
        self.max_length = max_length
        self.submitted = False

    def add_text(self, text):
        if not self.submitted:
            self.text = (self.text + text)[:self.max_length]

    def backspace(self):
        if not self.submitted:
            self.text = self.text[:-1]

    def submit(self):
        name = self.text.strip()

        if self.submitted or not name:
            return None

        self.submitted = True
        return name
    def handle_event(self, event):
        if event.type == pygame.TEXTINPUT:
            self.add_text(event.text)

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.backspace()

            elif event.key == pygame.K_RETURN:
                return self.submit()

        return None