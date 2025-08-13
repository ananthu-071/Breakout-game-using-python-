from turtle import Turtle

MOVE_DISTANCE = 70

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.color('red')
        self.shape('square')
        self.penup()
        self.shapesize(stretch_wid=1,stretch_len=7)
        self.goto(x=0,y=-280)

    def move_left(self):
        self.backward(MOVE_DISTANCE)

    def move_right(self):
        self.forward(MOVE_DISTANCE)


