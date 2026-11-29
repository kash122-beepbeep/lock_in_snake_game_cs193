#importing what is needed for the snake game
import turtle
import random
import time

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

#creating food 
food_list = []
def food_setup():
    food = turtle.Turtle()
    food.speed(0)
    food.shape("circle")
    food.color("yellow")
    food.penup()
    food.goto(random.randint(-290, 290), random.randint(-290, 290))
    food_list.append(food)


# score and message setup
score = 0
high_score = 0
scoreboard = turtle.Turtle()
scoreboard.hideturtle()
scoreboard.penup()
scoreboard.color("white")
scoreboard.goto(0,290)

message = turtle.Turtle()
message.hideturtle()
message.penup()
message.color("white")

def update_score():
    scoreboard.clear()
    scoreboard.goto(0, 290)
    scoreboard.write(
        f"Score: {score}    High Score: {high_score}",
        align="center",
        font=("Times New Roman ", 24, "normal")
    )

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

food_setup()
update_score()
# create a list to store snake body segments
segments = []

while True:
    time.sleep(0.1)
    wn.update()
    for food in food_list:
        if head.distance(food) < 20:
            foodx = random.randint(-290, 290)
            foody = random.randint(-290, 290)
            food.goto(foodx, foody)
            score += 1
            if score > high_score:
                high_score = score
            scoreboard.clear()     
            scoreboard.write(f'Score: {score}  High Score: {high_score}', align='center', font=('Times New Roman', 24, 'normal'))   

            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("white")
            new_segment.penup()
            segments.append(new_segment)

    
    for i in range(len(segments)-1, 0, -1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x, y)
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

wn.mainloop()
