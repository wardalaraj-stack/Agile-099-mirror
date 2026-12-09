import pygame

from src.model.snake import Snake

class Player:
    def __init__(self, snakex, snakey, key_imputs, color):
        self.__snake = Snake(snakex, snakey,color)
        self.__key_imputs = key_imputs
        

    def get_snake(self):
        return self.__snake

    def change_colour(self, color):
        self.__snake.set_colour(color)