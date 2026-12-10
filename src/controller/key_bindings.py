import pygame
import copy
import src.model.save_keybinds

class key_bindings:
    Error = "You have an unbound key"
    def __init__(self):
        self.__playersdirection = {

           "p1" :{
            "up": pygame.K_UP,
            "down": pygame.K_DOWN,
            "left": pygame.K_LEFT,
            "right": pygame.K_RIGHT,},
            
            "p2" :{
            "up": pygame.K_w,
            "down": pygame.K_s,
            "left": pygame.K_a,
            "right": pygame.K_d,
           },      
        }
        data, error = src.model.save_keybinds.read_keybinds()
        if error is None:
            self.__playersdirection = data

    def get_key(self, player, direction):
        return self.__playersdirection[player][direction]
    
    def get_keybinds(self):
        return copy.deepcopy(self.__playersdirection)

    def find_owner(self, key, ignore_player, ignore_direction):
        for player, direction in self.__playersdirection.items():
            for direction_name, stored_key in direction.items():
                if player == ignore_player and direction_name == ignore_direction:
                    continue
                if stored_key == key:
                    return player, direction_name
        return None

    def set_key(self, player, direction, key):
        owner = self.find_owner(key, player, direction)
        if owner != None:
            owner_player, owner_direction = owner
            self.__playersdirection[owner_player][owner_direction] = None
        self.__playersdirection[player][direction] = key
        return owner

    def has_unbound_key(self):
        return any(None in directions.values() for directions in self.__playersdirection.values())
    
    def save(self):
        src.model.save_keybinds.write_keybinds(self.__playersdirection)