from turtle import Turtle
DISTANCE = 20


class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        # self.setheading(90)
        self.goto(position)

    def up(self):
        new_y = self.ycor() + DISTANCE
        self.goto(x=self.xcor(), y=new_y)
        # self.forward(DISTANCE)

    def down(self):
        new_y = self.ycor() - DISTANCE
        self.goto(x=self.xcor(), y=new_y)
        # self.backward(DISTANCE)
