#defines de size of every module of the snake and how many modules there are
SNAKE_WIDTH = 2 
SNAKE_HEIGHT = SNAKE_WIDTH
snake_size = 1

#variables for caracteristics
speed = 10
lifes = 3

points = 0

class Snake():
    def __init__(self):
        self.SNAKE_WIDTH = SNAKE_WIDTH
        self.SNAKE_HEIGHT = SNAKE_HEIGHT

        self.size = snake_size
        self.speed = speed
        self.lifes = lifes

    #adds to the size of the snake and return it's new value
    def Grow_size(size):
        size += 1
        return size