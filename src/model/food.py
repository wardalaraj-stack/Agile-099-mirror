
import random
from src.view.ui_style import Colors

class Food:
    def __init__(self, x = -101, y = -101):
        self.__color = Colors.FOOD
        self.__currentPosition = (x, y)
        self.__score = 1  # added score as an attribute


    def newFood(self, x, y):
        food_1 = 6  # probability 60 %
        food_3 = 3  # probability 30 %
        food_5 = 1  # probability 10 %
        
        food_probability = [1] * food_1 + [3] * food_3 + [5] * food_5
        
        select_food_type = random.randint(0, 9)
        selected_food_type = food_probability[select_food_type]
        
        # new food color logic
        if selected_food_type == 5:
            self.__color = Colors.SCORE_5_FOOD
            self.__score = 5

        elif selected_food_type == 3:
            self.__color = Colors.SCORE_3_FOOD
            self.__score = 3

        else:
            self.__color = Colors.SCORE_1_FOOD
            self.__score = 1

        self.__currentPosition = (x, y)


    def getFood(self):
        return self.__currentPosition


    def getColor(self):
        return self.__color
    
    # method for getting the score to replace hard code
    def getScore(self):
        return self.__score
