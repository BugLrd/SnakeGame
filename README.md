# Snake Game

A classic Snake game implementation using Python and Pygame.

## Features

- **Smooth Gameplay:** Simple and responsive controls.
- **Multiple States:** Includes playing, paused, and game-over states.
- **Score Tracking:** Keep track of your score as you collect food.
- **Classic Mechanics:** Snake grows as it eats food, and the game ends upon colliding with the border or itself.

## Prerequisites

- Python 3.x
- [Pygame Community Edition (pygame-ce)](https://pygame-community.org/)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/BugLrd/SnakeGame.git
   cd SnakeGame
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play

Run the game by executing the main script:
```bash
python3 game.py
```

### Controls

- **Movement:** `Arrow Keys` or `W, A, S, D`
- **Pause/Resume:** `Space`
- **Reset (in Pause/GameOver):** `R`
- **Quit (in Pause/GameOver):** `Q`

## Project Structure

- `constants.py`: Configuration constants (screen size, cell size, etc.).
- `game.py`: Main game entry point and loop.
- `game_states.py`: Logic for different game states (playing, paused, game over).
- `objects.py`: Classes for game objects (Snake, Food, Border).
- `renderer.py`: Handling all rendering operations using Pygame.
- `requirements.txt`: Project dependencies.
