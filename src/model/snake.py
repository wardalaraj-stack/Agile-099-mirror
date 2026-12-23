


class Snake:
    """Stores the snake's position, body, direction, and color."""
    def __init__(self, x, y, colour):
        self.__head = (x, y)
        self.__body = [(x, y)]
        self.__direction = (1, 0)
        self.__color = colour
        self.__health = 100
        self.__snake_speed = 6
        self.__startingBodyLenght = 1
        self.__foodEaten = 0
        self.__isAlive = True
        self.spawnBody()

    def get_starting_lenght(self):
        return self.__startingBodyLenght
    
    def get_head(self):
        return self.__head

    def get_body(self):
        # Prevents direct modification of the snake's body.
        return self.__body.copy()

    def get_direction(self):
        return self.__direction

    def get_color(self):
        return self.__color

    def get_snake_speed(self):
        return self.__snake_speed

    def get_food_eaten(self):
        return self.__foodEaten

    def get_is_alive(self):
        return self.__isAlive

    def get_health(self):
        return self.__health
    
    def set_direction(self, x, y):
        self.__direction = (x, y)

    def set_head(self, x, y):
        self.__head = (x, y)

    def set_colour(self, colour):
        self.__color = colour

    def set_is_alive(self, alive):
        self.__isAlive = alive

    def reduce_health(self):
        self.__health -= 1

    def spawnBody(self):
        """creates the body for the snake"""
        for i in range(self.get_starting_lenght() + 1):
            self.set_body(i, self.get_head()[0] - ( (i+1) *self.get_direction()[0]), self.get_head()[1] - ((i+1) * self.get_direction()[1]))

    def set_body(self, index, x, y):
            """Increeses the leanght of the snake and moves individual cells"""
            if (index >= len(self.get_body())):
                self.__body.append((x,y))
            else:
                self.__body[index] = (x, y)

    def removeLastTail(self):
            """removes the last piece of the snake to mimic it moving along"""
            return self.__body.pop(len(self.get_body())-1)

    def cut_snake_in_half(self):
        self.__body = self.get_body()[0: (len(self.get_body()) + self.get_starting_lenght())//2]
        self.__foodEaten = (self.__foodEaten//2) -1

    def increase_food_eaten(self):
        self.__foodEaten += 1

    def double_lenght(self):
        for i in range(self.get_starting_lenght() + self.get_food_eaten()):
            self.increase_food_eaten()

    def snake_update(self):
        """updates the function that need to be called whenever the snake moves""" 
        if self.get_is_alive():         
            self.snakeBodyMovement()
            self.snake_move()     

    def snake_move(self):
        if self.get_is_alive():
            self.set_head(self.get_head()[0] + self.get_direction()[0], self.get_head()[1] + self.get_direction()[1])

    def snakeBodyMovement(self):
        """moves the entire snake"""
        for i in range(len(self.get_body()), -1, -1):
            if not(i == 0):
                self.set_body(i, self.get_body()[i-1][0], self.get_body()[i-1][1])
                continue

            self.set_body(i, self.get_head()[0], self.get_head()[1])
            if(len(self.get_body()) -1 > self.get_food_eaten() + self.get_starting_lenght()):
                self.removeLastTail()


    