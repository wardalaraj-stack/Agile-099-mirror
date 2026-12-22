import random
import pygame
from src.view.ui_style import Layout
from src.model.collision import hits_obstacle

class Obstacle_creation:
   
    def __init__(self, x = -100, y = -100):
        self.__color = (255, 0, 0)
        self.__currentPosition = (x, y)
        self.__updateTimer = 0

    def new_obstacles(self, x, y):
       self.__currentPosition = (x, y)

    def update_possition(self, x, y):
        self.__updateTimer += 1
        if(self.__updateTimer == 20):
            self.activePower(False)
            self.__currentPosition = (x, y) 
        if(self.__updateTimer == 45):
            self.__currentPosition = (-100, -100)
            self.__updateTimer = 0    
    
    def get_obstacles(self):
            return self.__currentPosition
    
    def get_color(self):
            return self.__color


    
