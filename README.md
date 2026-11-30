# Lock In Snake Game
A study tool that helps you revise flashcards while playing a classic Snake game.

## The Problem
The problem I aim to solve is one I've personally dealt with myself: zoning out while trying to study flashcards or memorize concepts, because it's hard to do in an engaging way. By putting that memorization in a simple game, Lock In helps increase focus and retention, since you need to know your flashcards to stay alive in the game.

## How It Works
Once you start the game, you're prompted to add your flashcards. At this stage of development you can add anywhere from 3 to 10 cards, each with a term and a definition, which you'll be tested on as you play. The game works like a normal Snake game, but every three foods you get tested on a flashcard: a definition pops up and you type the term. Cards come up in a random order, and any card you get wrong comes back again sooner so you get more practice on it. You start with 3 lives, and getting a flashcard wrong loses you a life, just like a normal collision with a wall or your own body. After a card or a crash, press SPACE to keep playing. When you run out of lives, the game shows how many flashcards you got right, and you can press R to play again. Your high score is saved between sessions.

![System diagram](system_diagram_revised.png)

### What changed since HW 9
- **Pygame → turtle:** turtle felt like an easier option for the visuals I was going for
- **Cards typed in at the start instead of loaded from a JSON/CSV file:** it makes it more easily personalizable and user friendly, and doesn't require users to make their own file and import it, which would've been tricky
- **Quiz pop-ups instead of answer choices as food tiles:** pop-ups where you can type make more sense, and having the answers as food tiles would make the game board too busy
- **Exact matching → `normalize()`:** At first I was going to keep answers as an exact match, but I felt that normalizing them was a little more user friendly, so players aren't penalized for just an extra space or messed-up capitalization.

## Tech Stack
- **Language:** Python 3
- **Libraries:** `turtle`, `random`, `time`, `math` and `tkinter`. These are all built into Python, so there's nothing extra to install.
- **Data storage:** the high score is saved in `high_score.txt` in the project folder. Flashcards aren't saved yet, so you type them in each time you play.

## Setup
1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Clone the repo:
```bash
   git clone https://github.com/kash122-beepbeep/lock_in_snake_game_cs193.git
   cd lock_in_snake_game_cs193
```
3. Run it:
```bash
   python3 lockinsnake.py
```
   On Windows, use `python lockinsnake.py` instead.

### Example run
**Input**, typed at the start:

| Term | Definition |
|---|---|
| H2O | water |
| CO2 | carbon dioxide |
| He | helium |
| H | hydrogen |

**Output** (cards come up in a random order, so yours may differ):
- After the 3rd food, a pop-up shows the definition of one of your cards, for example *"water"*. Typing `h2o` gives **"Correct!"**, because capitalization doesn't matter, and the game continues after SPACE.
- After the 6th food, another definition pops up, for example *"helium"*. Typing `H` gives **"Wrong! You lost a life"** and *"The term was: He"*, and one heart disappears. That card will come back again soon.
- Crashing into a wall also loses a life, and the snake restarts from the middle.


## Controls
- **Arrow keys:** move the snake
- **SPACE:** continue after a flashcard or a crash
- **R:** restart after game over

## Roadmap
- [x] Snake movement, food and a growing body
- [x] Wall and body collisions
- [x] 3 lives, shown as hearts
- [x] Flashcard entry (3–10 cards, term and definition)
- [x] Flashcard testing every 3 foods; wrong answers lose a life
- [x] Shuffled cards, with missed cards coming back sooner
- [x] A single `lose_life()` function for both wrong answers and collisions
- [x] Answer normalizing, so extra spaces and capitalization don't count against you
- [x] Pause with SPACE, restart with R
- [x] Schedule feature: save the high score between sessions
- [ ] Save flashcards to a file, so you don't have to rewrite them each time
- [ ] Work on the visual interface to make the game more aesthetically pleasing
- [ ] Known limitation: closing the window during card setup shows an error
## Demo
[Watch the video walkthrough](https://youtu.be/h95ZPzvYvog)