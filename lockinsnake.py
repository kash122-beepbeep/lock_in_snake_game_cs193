#importing what is needed for the snake game
import turtle
import random

#setting up the screen
wn = turtle.Screen()
wn.title("Lock In Snake Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

#creating snake head
head = turtle.Turtle()
head.shape("square")
head.color("white")
head.penup()
head.goto(0,0) #starting position for snake
head.direction = "stop"

#creating functions for head movement
def go_up():
    if head.direction != "down":
        head.direction = "up"
def go_down():
    if head.direction != "up":
        head.direction = "down"
def go_left():
    if head.direction != "right":
        head.direction = "left"
def go_right():
    if head.direction != "left":
        head.direction = "right"
def move():
    if head.direction == 'up':
        head.sety(head.ycor() + 20)
    if head.direction == 'down':
        head.sety(head.ycor() - 20)
    if head.direction == 'left':
        head.setx(head.xcor() - 20)
    if head.direction == 'right':
        head.setx(head.xcor() + 20)

#connect the head movement functions to arrow key presses
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, 'Down')
wn.onkeypress(go_left, 'Left')
wn.onkeypress(go_right, 'Right')

while True:
    wn.update()
    move()
    
wn.mainloop()
