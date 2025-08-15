from turtle import Turtle
START_POS=[(0,0),(-20,0),(-40,0)]
MOVE_DIST=20
UP=90
DOWN=270
RIGHT=0
LEFT=180
class Snake:
    def __init__(self):
        self.segments=[]
        self.create_snake()
        self.head=self.segments[0]

    def create_snake(self):
        for pos in START_POS:
            self.add_seg(pos)

    
    def add_seg(self, position):
        new_seg = Turtle("square")
        new_seg.color("yellow")
        new_seg.penup()
        new_seg.goto(position)
        self.segments.append(new_seg)
        if len(self.segments) == 1:
            new_seg.shape("triangle")  # Snake head like a real snake
            new_seg.setheading(0)       

    def extend_snake(self):
        self.add_seg(self.segments[-1].position())

    
    def move(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            x=self.segments[seg_num-1].xcor()
            y=self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(x,y)
        self.head.forward(MOVE_DIST)

    def up(self):
        if self.head.heading()!=DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading()!=UP:
            self.head.setheading(DOWN)
    def right(self):
        if self.head.heading()!=LEFT:
            self.head.setheading(RIGHT)
    def left(self):
        if self.head.heading()!=RIGHT:
            self.head.setheading(LEFT)


