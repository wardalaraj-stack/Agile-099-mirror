class Powerups:
   
    def __init__(self, x = -100, y = -100):
        self.__color = (255, 0, 0)
        self.__currentPosition = (x, y)
        self.__updateTimer = 0
        self.__goldenApple = False
        self.__ghost = False

    def newPowerups(self, x, y):
       self.__currentPosition = (x, y)

    def update_possition(self, x, y):
        self.__updateTimer += 1
        if(self.__updateTimer == 20):
            self.__currentPosition = (x, y)
        if(self.__updateTimer == 45):
            self.__currentPosition = (-100, -100)
            self.__updateTimer = 0
        

    def getPowerups(self):
        return self.__currentPosition

    def get_ghost(self):
        return self.__ghost

    def getColor(self):
        return self.__color

    def powerup1():
        """double length"""
        pass