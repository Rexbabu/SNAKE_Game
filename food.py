from turtle import Turtle
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        self.color("green")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        x=random.randint(-280,280)
        y=random.randint(-280,280)

        self.goto(x,y)
    
class BonusFood(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()            
        self.shapesize(stretch_len=1.2, stretch_wid=1.2)
        self.color("red")
        self.speed("fastest")
        self.goto(1000, 1000)  # Hide off-screen initially
        self.visible = False
        self.spawn_time = None


    def refresh(self):
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        self.goto(x, y)

        