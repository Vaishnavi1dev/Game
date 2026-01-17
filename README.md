# Coin Catcher - Hand Control 🎮✋

A fun arcade-style game where you catch falling coins using hand gestures detected through your webcam! Features smooth animations, particle effects, and enhanced visual feedback.

## ✨ Features

- **Smooth hand tracking** using MediaPipe - control the basket with natural palm movements
- **Enhanced visual effects** - glowing coins, particle explosions, screen shake
- **Progressive difficulty** - coins fall faster as you play longer
- **Smooth animations** - fluid basket movement, rotating coins, animated UI
- **Sound effects** for catching, missing, and game over
- **Lives system** - you have 3 lives before game over
- **Play again functionality** - restart instantly without closing the game
- **Keyboard fallback** for debugging (arrow keys)

## 🎮 Demo

Move your hand left and right in front of your webcam to control the basket and catch the falling coins! The game features smooth particle effects when you catch coins and satisfying visual feedback.

## 📋 Requirements

- Python 3.7+
- Webcam
- Good lighting for hand tracking

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/coin-catcher-hand-control.git
cd coin-catcher-hand-control
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note:** If you get NumPy compatibility errors, run:
```bash
pip install "numpy<2"
```

## 🎯 Usage

Run the game:
```bash
python game.py
```

**Controls:**
- Move your hand left/right in front of the webcam to control the basket
- Arrow keys (left/right) as keyboard fallback
- **SPACE** - Play again when game over
- **ESC** - Exit game
- Close the window to end the game anytime

## 🕹️ How to Play

1. Position yourself in front of your webcam with good lighting
2. Move your hand to control the blue glowing basket at the bottom
3. Catch the golden coins to increase your score
4. Don't let coins fall - you only have 3 lives!
5. The game gets progressively harder as coins fall faster
6. When you lose, press SPACE to play again or ESC to exit

## 🎨 Visual Features

- **Smooth basket movement** with physics-based acceleration
- **Animated coins** that rotate and pulse with glow effects
- **Particle explosions** when catching coins
- **Screen shake** when losing lives
- **Animated starfield background**
- **Smooth score counter** with floating score text
- **Gradient backgrounds** and glow effects throughout

## 📦 Dependencies

- `pygame>=2.5.0` - Game engine and graphics
- `opencv-python>=4.8.0` - Webcam capture
- `mediapipe>=0.10.0` - Hand tracking AI
- `numpy<2` - Mathematical operations (compatibility requirement)

## 🚀 Deployment

Want to share your game? Check out `deploy_guide.md` for options including:
- Creating standalone executables
- GitHub releases
- Web deployment
- Gaming platform uploads

## 📄 License

MIT License - feel free to use and modify!

## 🎵 Credits

Sound effects from OpenGameArt and similar free resources.
