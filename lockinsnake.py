#importing what is needed for the snake game
import turtle
import random
import time
import math
import tkinter

#setting up the screen
wn = turtle.Screen()
wn.title("Lock In Snake Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

# creating a custom heart shape
heart_shape = tuple(
    (16 * math.sin(t) ** 3 * 1.2,
     (13 * math.cos(t) - 5 * math.cos(2*t)
      - 2 * math.cos(3*t) - math.cos(4*t)) * 1.2)
    for t in [i * 2 * math.pi / 100 for i in range(100)]
)

wn.register_shape("heart", heart_shape)

#creating snake head
head = turtle.Turtle()
head.shape("square")
head.color("white")
head.penup()
head.goto(0,0) #starting position for snake
head.direction = "stop"

# the direction the snake ACTUALLY moved last tick
# (used to stop the snake reversing into itself if two keys are pressed quickly)
last_moved = "stop"

# create a list to store snake body segments
segments = []

#creating food
food_list = []

def random_food_position():
    # food sits on the same grid the snake moves on and doesnt spawn on the snake or hearts
    while True:
        x = random.randrange(-280, 281, 20)
        y = random.randrange(-280, 241, 20)
        on_snake = head.distance(x, y) < 20 or any(s.distance(x, y) < 20 for s in segments)
        if not on_snake:
            return x, y

def food_setup():
    food = turtle.Turtle()
    food.speed(0)
    food.shape("circle")
    food.color("yellow")
    food.penup()
    food.goto(random_food_position())
    food_list.append(food)


# score and message setup
score = 0
high_score = 0
lives = 3
game_over = False
pause = False

scoreboard = turtle.Turtle()
scoreboard.hideturtle()
scoreboard.penup()
scoreboard.color("white")
scoreboard.goto(0,290)

# creating heart turtles to represent lives
hearts = []

for i in range(3):
    heart = turtle.Turtle()
    heart.shape("heart")
    heart.setheading(90)
    heart.color("red")
    heart.penup()
    heart.shapesize(stretch_wid=0.35, stretch_len=0.35)
    heart.goto(200 + (i * 30), 265)
    hearts.append(heart)

message = turtle.Turtle()
message.hideturtle()
message.penup()
message.color("white")

def update_score():
    scoreboard.clear()
    scoreboard.goto(0, 260)
    scoreboard.write(
        f"Score: {score}    High Score: {high_score}",
        align="center",
        font=("Times New Roman", 20, "normal")
    )

#creating functions for head movement 
def go_up():
    if last_moved != "down" and not game_over and not pause:
        head.direction = "up"
def go_down():
    if last_moved != "up" and not game_over and not pause:
        head.direction = "down"
def go_left():
    if last_moved != "right" and not game_over and not pause:
        head.direction = "left"
def go_right():
    if last_moved != "left" and not game_over and not pause:
        head.direction = "right"

def move():
    global last_moved
    if head.direction == 'up':
        head.sety(head.ycor() + 20)
    if head.direction == 'down':
        head.sety(head.ycor() - 20)
    if head.direction == 'left':
        head.setx(head.xcor() - 20)
    if head.direction == 'right':
        head.setx(head.xcor() + 20)
    last_moved = head.direction

# continue game after pause
def continue_game():
    global pause

    if pause and not game_over:
        pause = False
        message.clear()

# adding a lose snake function for when the user loses
def snake_lose():
    global lives, game_over, pause, last_moved

    if game_over or pause:
        return

    lives -= 1
    hearts[lives].hideturtle()

    # reset the snake head
    head.goto(0, 0)
    head.direction = "stop"
    last_moved = "stop"

    # keep the snake body but stack it under the head;
    # it uncoils behind the head whichever way the player goes next to continue gameplay smoothly
    for segment in segments:
        segment.goto(0, 0)

    update_score()

    if lives <= 0:
        game_over = True
        message.goto(0, 0)
        message.write("GAME OVER", align="center", font=("Arial", 30, "bold"))
        message.goto(0, -40)
        message.write("Press R to play again", align="center", font=("Arial", 18, "bold"))
    else:
        pause = True
        message.goto(0, -50)
        message.write("Press SPACE to continue", align="center", font=("Arial", 18, "bold"))

# restart after game over
def restart_game():
    global score, lives, game_over, pause, last_moved

    if not game_over:
        return

    for segment in segments:
        segment.hideturtle()
    segments.clear()

    score = 0
    lives = 3
    game_over = False
    pause = False
    for heart in hearts:
        heart.showturtle()

    head.goto(0, 0)
    head.direction = "stop"
    last_moved = "stop"

    for food in food_list:
        food.goto(random_food_position())

    message.clear()
    update_score()

#connect the head movement functions to arrow key presses
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, 'Down')
wn.onkeypress(go_left, 'Left')
wn.onkeypress(go_right, 'Right')
wn.onkeypress(continue_game, "space")
wn.onkeypress(restart_game, "r")

food_setup()
update_score()

try:
    while True:
        time.sleep(0.1)
        wn.update()

        if not game_over and not pause and head.direction != "stop":

            for food in food_list:
                if head.distance(food) < 20:
                    score += 1
                    if score > high_score:
                        high_score = score
                    update_score()

                    new_segment = turtle.Turtle()
                    new_segment.speed(0)
                    new_segment.shape("square")
                    new_segment.color("white")
                    new_segment.penup()
                    # place it at the tail (instead of flashing at 0,0)
                    tail = segments[-1] if segments else head
                    new_segment.goto(tail.xcor(), tail.ycor())
                    segments.append(new_segment)

                    food.goto(random_food_position())

            for i in range(len(segments)-1, 0, -1):
                x = segments[i-1].xcor()
                y = segments[i-1].ycor()
                segments[i].goto(x, y)

            if len(segments) > 0:
                x = head.xcor()
                y = head.ycor()
                segments[0].goto(x, y)

            move()

            # wall collision game lose
            if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
                snake_lose()

            # body collision lose
            for segment in segments:
                if segment.distance(head) < 20:
                    snake_lose()
                    break
except (turtle.Terminator, tkinter.TclError):
    # closing the window while the loop is running would otherwise crash with an error because the while true would keep running
    pass