# python-pacman-clone

A classic Pac-Man game implementation in Python.

## 🎮 How to Run

### Prerequisites
- Python 3.7 or higher
- pygame library

### Installation
1. Install pygame:
```bash
pip install pygame
```

### Running the Game
```bash
python main.py
```

## 🎯 Game Controls
- **Arrow Keys**: Move Pac-Man
- **P**: Pause/Resume game
- **ESC**: Exit game

## 🕹️ How to Play
1. Navigate Pac-Man through the maze
2. Eat all the pellets to complete the level
3. Avoid the ghosts (Blinky, Pinky, Inky, Clyde)
4. Collect power pellets to temporarily turn the tables on ghosts
5. Eat fruit for bonus points

## 📁 Project Structure
- `main.py` - Entry point and game loop
- `game.py` - Core game logic and state management
- `pacman.py` - Pac-Man character implementation
- `ghost.py` - Ghost AI and behavior
- `maze.py` - Maze layout and collision detection
- `renderer.py` - Graphics and rendering engine
- `levels.py` - Level definitions and progression
- `events.py` - Event handling system
- `direction.py` - Direction utilities
- `config.py` - Game configuration settings

## 🏆 Scoring
- Pellet: 10 points
- Power Pellet: 50 points
- Ghost (when powered): 200 points
- Fruit: Varies by type (100-5000 points)

## 🎨 Features
- Classic Pac-Man gameplay
- Multiple levels with increasing difficulty
- Smart ghost AI with different personalities
- Smooth animations and graphics
- Score tracking and high scores

## 🐛 Troubleshooting
- If the game doesn't start, make sure pygame is installed
- Ensure you're running Python 3.7 or higher
- Check that all game files are in the same directory

## 📝 License
This project is for educational purposes.

Enjoy playing! 🍒
