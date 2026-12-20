### Snake game

A classic Snake Game built using **Python** and **Pygame**, featuring grid-based movement, apple collection, snake growth, and collision detection.

This project was developed to explore the fundamentals of game development using Python, including game loops, event handling, coordinate systems, and real-time input processing.

## Gameplay Preview

![Snake Game Gameplay](assets/gameplay.gif)

### Features

- **Grid-Based Movement:** The snake moves across a structured grid.
- **Keyboard Controls:** Control the snake using the arrow keys.
- **Apple Collection:** Collect randomly generated apples to increase the snake's length.
- **Dynamic Growth:** The snake grows whenever it eats an apple.
- **Collision Detection:** Detects collisions with the screen boundaries and the snake's own body.
- **Automatic Restart:** The game resets automatically when a collision occurs.
- **Grid Completion:** The game stops when the snake fills the entire grid.

### Controls

| Key | Action |
|:---:|---|
| ⬆️ Up Arrow | Move Up |
| ⬇️ Down Arrow | Move Down |
| ⬅️ Left Arrow | Move Left |
| ➡️ Right Arrow | Move Right |

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pygame | Game development, graphics, keyboard input, and display management |

### Getting Started

Follow these steps to run the project locally.

### Prerequisites

- Python 3.x
- pip (Python package installer)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/48kashviyye/Snake-game.git
```

### 2. Navigate to the Project Directory

```bash
cd "Snake game"
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Game

```bash
python main.py
```

Enjoy playing!

## Concepts Explored

Building this project helped me understand and apply several Python and game development concepts:

- **Game Loop:** Continuously updating the game state and rendering frames.
- **Event Handling:** Processing keyboard inputs using Pygame events.
- **Lists and Tuples:** Managing the snake's body segments and movement directions.
- **Coordinate Systems:** Representing positions and movement on a grid.
- **Collision Detection:** Checking for wall collisions, self-collisions, and apple collection.
- **Random Number Generation:** Generating random apple positions.
- **Virtual Environments:** Managing project-specific Python dependencies.
- **Git and GitHub:** Tracking changes and maintaining the project repository.

## Future Improvements

Some ideas for extending the project:

- Add a scoring system and high-score tracking.
- Introduce sound effects and background music.
- Add custom sprites and improved visual styling.
- Implement difficulty levels with increasing movement speed.
- Add a start screen and game-over screen.