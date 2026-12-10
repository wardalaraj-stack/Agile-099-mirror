import pygame

default_directions = {
            "up": (0,-1),
            "down": (0,1),
            "left": (-1,0),
            "right": (1,0),
        }
class KeyInput:

    def __init__(self, key_binding, player):
        self.__current_direction = (1,0)
        self.__direction = self.build_direction_dictionary(key_binding, player)

    def build_direction_dictionary (self, key_binding, player):
        result = {}
        for direction_name, item in default_directions.items():
            key = key_binding.get_key(player, direction_name)
            if key is not None:
                result[key] = item
        return result

    def get_direction(self):
        return self.__current_direction

    def set_direction(self, event):
        if event.type == pygame.KEYDOWN and event.key in self.__direction and self.__direction[event.key] != (-self.__current_direction [0], -self.__current_direction [1]):
            self.__current_direction = self.__direction[event.key]
