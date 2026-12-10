from src.controller.player import Player

class PlayerHouse:
    """stores and initialises new players"""
    def __init__(self):
        self.listOfPlayers = []  
        
    def get_players(self):
        return self.listOfPlayers

    def get_player1(self):
        return self.listOfPlayers[0]

    def get_player2(self):
        return self.listOfPlayers[1]

    def add_players(self, x, y, key_imputs, colour):
        if(len(self.listOfPlayers)< 2):
            self.listOfPlayers.append(Player(x, y, key_imputs, colour))

    def remove_player(self):
        if(len(self.listOfPlayers)> 0):
            self.listOfPlayers.pop()

    def update_keybind(self, index, keybind):
        self.listOfPlayers[index].change_keybind(keybind)