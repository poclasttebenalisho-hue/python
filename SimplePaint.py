from turtle import *

t = Turtle()
t.color('blue')
t.width(5)
t.shape('circle')
t.pendown()
t.speed(100)

def draw(x, y):
    t.goto(x, y)

def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def setGreen():
    t.color('green')

def setBlue():
    t.color('blue')

def setRed():
    t.color('red')

def setYellow():
    t.color('yellow')

def setBlack():
    t.color('black')

def setWhite():
    t.color('White')

def stepRight():
    t.goto(t.xcor() + 5, t.ycor())

def stepLeft():
    t.goto(t.xcor() - 5, t.ycor())

def stepUp():
    t.goto(t.xcor(), t.ycor() + 5 )

def stepDown():
    t.goto(t.xcor(), t.ycor() -5 )

def size1():
    t.pensize(1)

def size5():
    t.pensize(5)

def size9():
    t.pensize(9)

def bF():
    t.begin_fill()

def eF():
    t.end_fill()


scr = t.getscreen()

scr.listen()
scr.onkey(setGreen, 'g')
scr.onkey(setBlue, 'b')
scr.onkey(setRed, 'r')
scr.onkey(setYellow, 'y')
scr.onkey(setBlack, 'k')
scr.onkey(setWhite, 'w')
scr.onkey(stepRight, 'Right')
scr.onkey(stepLeft, 'Left')
scr.onkey(stepUp, 'Up')
scr.onkey(stepDown, 'Down')
scr.onkey(bF, 'F')
scr.onkey(eF, 'e')

scr.onkey(size1, '1')
scr.onkey(size5, '5')
scr.onkey(size9, '9')
 

scr.onscreenclick(move)

t.ondrag(draw)
