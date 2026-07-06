# 2048 Game - Flet Implementation

A concise implementation of the classic 2048 game using Python and the Flet framework.
![alt text](assets/README/demo1.png)

## Features

- 🎮 Classic 2048 gameplay
- 🎨 Aesthetic UI design with color-coded tiles
- ⌨️ Keyboard controls (arrow keys)
- 📊 Score tracking
- 🎯 Game over detection and restart functionality
- 📱 Responsive window, supports maximization
- 🔄 Auto-centering layout

## Game Rules

2048 is a number puzzle game where the goal is to combine tiles with the same numbers to reach 2048.

- Use arrow keys to move all tiles
- Tiles with the same number merge automatically when adjacent
- A new 2 or 4 appears randomly after each move
- Game ends when no moves are possible
- Reaching 2048 wins (but you can continue for higher scores)

## Requirements

- Python 3.7+
- Flet library

## Installation

1. Clone or download the project
2. Set up a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
4. Install dependencies:

   ```bash
   pip install flet
   ```

## Running the Game

Run the game:

```bash
python main.py
```

## Controls

- **Arrow Keys**: Move tiles (up, down, left, right)
- **Restart Button**: Start a new game

## Project Structure

```
cst-2048/
├── main.py          # Main game file
├── README.md        # Project documentation (English)
├── README_CN.md     # Project documentation (Chinese)
└── .venv/           # Virtual environment (optional)
```

## UI Features

- Tiles use gradient colors from light to dark
- Numbers automatically adjust font size
- Rounded corners with modern design
- Resizable window with auto-centering content
- Chinese dialog prompts when game ends

## Technical Implementation

- Built with Flet framework for cross-platform desktop applications
- Complete game logic including movement, merging, and score calculation
- Intelligent game over detection algorithm
- Responsive UI layout

## Development Notes

The code is optimized and commented for easy understanding and maintenance. Main components:

- `Game2048` class: Core game logic
- `main()` function: UI initialization and event handling
- Color system: Based on classic 2048 game color scheme

## License

This project is for educational and entertainment purposes only.

---

Enjoy the game and challenge your high score! 🚀
