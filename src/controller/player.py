from src.model.snake import Snake

class Player:
    """contols all nessesary information about players"""
    def __init__(self, snakex, snakey, key_imputs, color):
        self.__snake = Snake(snakex, snakey, color)
        self.__key_imputs = key_imputs
        
    def get_snake(self):
        return self.__snake

    def get_keybinds(self):
        return self.__key_imputs

    def change_colour(self, color):
        self.__snake.set_colour(color)

    def change_keybind(self, key_bind):
        self.__key_imputs = key_bind