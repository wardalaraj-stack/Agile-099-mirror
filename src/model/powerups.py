import random
from src.view.ui_style import Colors

class Powerups:
   
    def __init__(self, x = -100, y = -100):
        self.__color = (255, 0, 0)
        self.__currentPosition = (x, y)
        self.__updateTimer = 0
        self.goldenApple = False
        self.ghostMode = False
        self.doubleLength = False
        self.minusScore = False
        self.minusLength = False
        self.powerIndex = 0
        self.gCounter = 0
        self.powerUps= {
            0: [self.goldenApple, Colors.APPLE],
            1: [self.ghostMode, Colors.GHOST],
            2: [self.minusScore, Colors.MINSCR],
            3: [self.minusLength, Colors.MINLEN],
            4: [self.doubleLength, Colors.DOUBLE]
        }
        
    def newPowerups(self, x, y):
       self.__currentPosition = (x, y)
       self.activePower(False)

    def update_possition(self, x, y):
        self.__updateTimer += 1
        if(self.__updateTimer == 20):
            self.activePower(False)
            self.__currentPosition = (x, y) 
        if(self.__updateTimer == 45):
            self.__currentPosition = (-100, -100)
            self.__updateTimer = 0
        
  

    def getPowerups(self):
        return self.__currentPosition

    def getColor(self):
        return self.__color
    
    """Functions for powerUps"""

    def consumedGoldenApple(self):
        if not self.goldenApple:
            return False
        self.goldenApple = False
        return True
    
    def consumedGhostMode(self):
        self.gCounter += 1
        if not self.ghostMode:
            self.gCounter = 0
            return False
        if self.gCounter == 5:
            self.ghostMode = False
            self.gCounter = 0
        return True
    
    def consumedDoubleLen(self):
        if not self.doubleLength:
            return False
        self.doubleLength = False
        return True
    
    def consumedMinusLen(self):
        if not self.minusLength:
            return False
        self.minusLength = False
        return True
    
    def consumedMinusScore(self):
        if not self.minusScore:
            return False
        self.minusScore = False
        return True
    
    def activePower(self, hitpowers):
        powerUps= {
            0: ["goldenApple", Colors.APPLE],
            1: ["ghostMode", Colors.GHOST],
            2: ["minusScore", Colors.MINSCR],
            3: ["minusLength", Colors.MINLEN],
            4: ["doubleLength", Colors.DOUBLE]
        }
        if hitpowers:
            setattr(self, powerUps[self.powerIndex][0], True)
        else:
            self.powerIndex= random.randint(0,4)
        self.__color = powerUps[self.powerIndex][1]

        