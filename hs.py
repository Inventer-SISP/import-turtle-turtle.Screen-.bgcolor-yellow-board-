import turtle
turtle.Screen().bgcolor("yellow")
board=turtle.Turtle()
#Trangle
board.forward(100)
board.left(120)
board.forward(100)
board.left(120)
board.forward(100)
board.left(120)
board.penup()
#square
board.goto(150,100)
board.pendown()
board.forward(200)
board.left(90)

board.forward(100)
board.left(90)

board.forward(100)
board.left(90)

board.forward(200)
board.left(90)
board.penup()
turtle.done()