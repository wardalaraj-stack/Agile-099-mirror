import pygame

from model.snake import Snake

class Player:
    def __init__(self, key_imputs, colour):
        self.__snake = Snake
        self.__key_imputs = key_imputs
        self.__snake.set_colour(colour)

    def get_snake(self):
        return self.__snake

    def change_colour(self, colour):
        self.__snake.set_colour(colour)