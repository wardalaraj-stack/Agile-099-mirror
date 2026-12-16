class Powerups:
   
    def __init__(self, x, y):
        self.__color = (255, 0, 0)
        self.__currentPosition = (x, y)

    def newPowerups(self, x, y):
       self.__currentPosition = (x, y)

    def getPowerups(self):
        return self.__currentPosition

    def getColor(self):
        return self.__color

    def powerup1():
        """double length"""
        pass