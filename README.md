# Coin Catcher - Hand Control 🎮✋

A fun arcade-style game where you catch falling coins using hand gestures detected through your webcam!

## Features

- **Hand tracking** using MediaPipe - control the basket with your palm movements
- **Progressive difficulty** - coins fall faster as you play
- **Sound effects** for catching, missing, and game over
- **Lives system** - you have 3 lives before game over
- **Keyboard fallback** for debugging (arrow keys)

## Demo

Move your hand left and right in front of your webcam to control the basket and catch the falling coins!

## Requirements

- Python 3.7+
- Webcam

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Vaishnavi1dev/coin-catcher-hand-control.git
cd coin-catcher-hand-control
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the game:
```bash
python game.py
```

**Controls:**
- Move your hand left/right in front of the webcam to control the basket
- Arrow keys (left/right) as keyboard fallback
- Close the window or lose all lives to end the game

## How to Play

1. Position yourself in front of your webcam
2. Move your hand to control the blue basket at the bottom
3. Catch the yellow coins to increase your score
4. Don't let coins fall - you only have 3 lives!
5. The game gets progressively harder as coins fall faster

## Dependencies

- `pygame` - Game engine and graphics
- `opencv-python` - Webcam capture
- `mediapipe` - Hand tracking AI

## License

MIT License - feel free to use and modify!

## Credits

Sound effects from OpenGameArt or similar free resources.
