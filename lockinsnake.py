# importing everything i need to build the game
import turtle
import random
import time
import math
import tkinter

# setting up screen 
wn = turtle.Screen()
wn.title("Lock In Snake Game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)  # we redraw the screen ourselves

food_per_card = 3  # test every 3 foods
game_speed = 0.1  # seconds between moves: fast enough to be fun but still easy to control

# making the flashcards in a term definition format (3 to 10 cards)
def create_cards():
    cards = []
    while len(cards) < 10:  # stop asking at 10 cards
        if len(cards) < 3:
            prompt = f"Card {len(cards) + 1}: type the TERM\n(you need at least 3 cards)"
        else:
            prompt = (f"Card {len(cards) + 1} of up to 10: type the TERM\n"
                      "(leave blank or press Cancel when you're done)")
        term = wn.textinput("New flashcard", prompt)

        # blank or Cancel: finish if there are 3+ cards, otherwise ask again
        if term is None or term.strip() == "":
            if len(cards) >= 3:
                break
            continue

        definition = wn.textinput("New flashcard", f"Type the DEFINITION for:\n{term.strip()}")

        # no definition: skip this card and ask for a new term
        if definition is None or definition.strip() == "":
            continue

        cards.append({"term": term.strip(), "definition": definition.strip()})

    return cards


def normalize(text):
    # so players aren't penalized for an extra space or messed-up capitals
    return " ".join(text.lower().split()).strip(".!?,")

# startup the flashcard set
flashcards = create_cards()

# setting up the deck
deck = []
def next_card():
    global deck
    if not deck:  # deck empty: reshuffle all cards
        deck = flashcards[:]
        random.shuffle(deck)
    return deck.pop()

cards_asked = 0
cards_correct = 0
foods_eaten = 0

# creating custom heart shape using math to track lives 
heart_shape = tuple(
    (16 * math.sin(t) ** 3 * 1.2,
     (13 * math.cos(t) - 5 * math.cos(2*t)
      - 2 * math.cos(3*t) - math.cos(4*t)) * 1.2)
    for t in [i * 2 * math.pi / 100 for i in range(100)]
)

wn.register_shape("heart", heart_shape)

# creating turtle for snake and food
head = turtle.Turtle()
head.shape("square")
head.color("white")
head.penup()
head.goto(0,0)
head.direction = "stop"

last_moved = "stop"  # the way the snake really moved last
segments = []        # the snake's body pieces

food_list = []

def random_food_position():
    # making sure food spawns on the grid, below the scoreboard, not on the snake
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

# setting up the score, hearts/lives, and messages
score = 0
# high score is saved in a file so it's still there next time you play
def load_high_score():
    try:
        with open("high_score.txt") as f:
            return int(f.read())
    except (FileNotFoundError, ValueError):
        return 0   # first time playing (no file yet) or the file is broken

def save_high_score():
    with open("high_score.txt", "w") as f:
        f.write(str(high_score))

high_score = load_high_score()
lives = 3
game_over = False
pause = False

scoreboard = turtle.Turtle()
scoreboard.hideturtle()
scoreboard.penup()
scoreboard.color("white")

hearts = []
for i in range(3):
    heart = turtle.Turtle()
    heart.shape("heart")
    heart.setheading(90)
    heart.color("red")
    heart.penup()
    heart.shapesize(stretch_wid=0.35, stretch_len=0.35)
    heart.goto(200 + (i * 30), 270)
    hearts.append(heart)

message = turtle.Turtle()
message.hideturtle()
message.penup()
message.color("white")

def show_message(lines, y=-50):
    # each line is (text, colour, size)
    message.clear()
    for text, colour, size in lines:
        message.color(colour)
        message.goto(0, y)
        message.write(text, align="center", font=("Arial", size, "bold"))
        y -= size + 14

def update_score():
    scoreboard.clear()
    scoreboard.goto(-290, 262)  # left side, away from the hearts
    text = f"Score: {score}   High: {high_score}"
    foods_left = food_per_card - (foods_eaten % food_per_card)
    text += f"   Cards: {cards_correct}/{cards_asked}   Next card in: {foods_left}"
    scoreboard.write(text, align="left", font=("Times New Roman", 14, "normal"))

# game functions
# function to add tail segments to the snake
def grow_snake():
    new_segment = turtle.Turtle()
    new_segment.speed(0)
    new_segment.shape("square")
    new_segment.color("white")
    new_segment.penup()
    tail = segments[-1] if segments else head
    new_segment.goto(tail.xcor(), tail.ycor())  # start at the tail
    segments.append(new_segment)

# function when you lose a life
def lose_life():
    global lives, game_over
    lives -= 1
    hearts[lives].hideturtle()
    if lives <= 0:
        game_over = True
    update_score()

# game over function for when you lose all your lives and are prompted to restart
def show_game_over(extra_lines=()):
    lines = list(extra_lines)
    lines.append(("GAME OVER", "white", 30))
    lines.append((f"You got {cards_correct} of {cards_asked} flashcards right", "white", 16))
    lines.append(("Press R to play again", "white", 18))
    show_message(lines, y=60)

# test function to actually test user on flashcards 
def ask_flashcard():
    # show a definition, player types the term
    global pause, cards_asked, cards_correct

    card = next_card()
    answer = wn.textinput("Flashcard: what's the term?",
                          f"Definition:\n{card['definition']}\n\nType the term:")
    wn.listen()  # get the arrow keys back after the pop-up

    cards_asked += 1
    if answer is not None and normalize(answer) == normalize(card["term"]):
        cards_correct += 1
        show_message([("Correct!", "lime green", 24),
                      ("Press SPACE to continue", "white", 18)])
    else:
        # wrong: lose a life, card comes back soon
        deck.insert(max(0, len(deck) - 2), card)
        lose_life()
        wrong_lines = [("Wrong! You lost a life", "orange", 24),
                       (f"The term was: {card['term']}", "orange", 18)]
        if game_over:
            show_game_over(wrong_lines)
        else:
            show_message(wrong_lines + [("Press SPACE to continue", "white", 18)])

    if not game_over:
        pause = True  # wait for SPACE
    update_score()

# functions to set up snake movements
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

# game pause, collisions and restart function
def continue_game():
    global pause
    if pause and not game_over:
        pause = False
        message.clear()

def snake_lose():
    # called when the snake hits a wall or itself
    global pause, last_moved

    if game_over or pause:
        return

    lose_life()

    head.goto(0, 0)
    head.direction = "stop"
    last_moved = "stop"

    # hide the body under the head; it grows back out as you move to avoid losing right away
    for segment in segments:
        segment.goto(0, 0)

    if game_over:
        show_game_over()
    else:
        pause = True
        show_message([("Press SPACE to continue", "white", 18)])

def restart_game():
    global score, lives, game_over, pause, last_moved
    global cards_asked, cards_correct, foods_eaten, deck

    if not game_over:
        return

    for segment in segments:
        segment.hideturtle()
    segments.clear()

    score = 0
    lives = 3
    cards_asked = 0
    cards_correct = 0
    foods_eaten = 0
    deck = []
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

# binding movement and functions to keys
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, 'Down')
wn.onkeypress(go_left, 'Left')
wn.onkeypress(go_right, 'Right')
wn.onkeypress(continue_game, "space")
wn.onkeypress(restart_game, "r")

food_setup()
update_score()

# main game loop
try:
    while True:
        time.sleep(game_speed)
        wn.update()

        if not game_over and not pause and head.direction != "stop":

            # eating food
            for food in food_list:
                if head.distance(food) < 20:
                    food.goto(random_food_position())
                    score += 1
                    if score > high_score:
                        high_score = score
                        save_high_score()

                    grow_snake()
                    foods_eaten += 1
                    update_score()

                    if foods_eaten % food_per_card == 0:
                        ask_flashcard()

            # don't move while paused
            if pause or game_over:
                continue

            # each body piece moves to where the one in front was
            for i in range(len(segments)-1, 0, -1):
                x = segments[i-1].xcor()
                y = segments[i-1].ycor()
                segments[i].goto(x, y)

            if len(segments) > 0:
                x = head.xcor()
                y = head.ycor()
                segments[0].goto(x, y)

            move()

            # hit a wall
            if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
                snake_lose()

            # hit own body
            for segment in segments:
                if segment.distance(head) < 20:
                    snake_lose()
                    break

except (turtle.Terminator, tkinter.TclError):
    pass  # window closed, stop quietly to avoid loop not finishing