# 🎮 Coin Catcher - Hand Tracking Game

A modern coin-catching game featuring real-time hand tracking control. Move your hand to control the basket and catch falling coins with smooth, responsive gameplay!

## ✨ Features

- ** Hand Tracking**: Computer vision-powered hand control using MediaPipe
- ** Keyboard Backup**: Arrow keys for reliable control
- ** Progressive Difficulty**: Speed increases continuously as you score
- ** Visual Effects**: Particle systems, screen shake, and smooth animations
- ** Audio Feedback**: Dynamic sound effects with volume scaling
- ** Play Again**: Instant restart with SPACE key

## 🚀 Quick Start

### Option 1: Build Executable (Recommended)
```bash
pip install -r requirements.txt
python build_exe.py
```
Then run `dist/CoinCatcher.exe` - Hand tracking and all features work!

### Option 2: Run from Source
```bash
pip install -r requirements.txt
python game.py
```

## 🎯 How to Play

- **Hand Control**: Move your hand left/right in front of camera
- **Keyboard**: LEFT/RIGHT arrow keys
- **Objective**: Catch falling coins, avoid missing them (3 lives)
- **Restart**: SPACE after game over, ESC to exit

## 🛠️ Tech Stack

- **Computer Vision**: MediaPipe hand landmark detection
- **Game Engine**: Pygame for graphics and audio
- **Build Tool**: PyInstaller for executable creation
- **Languages**: Python 3.11

## 📁 Project Structure

```
coin-catcher-hand-control/
├── game.py                  # Main game source
├── build_exe.py            # Build script (creates executable)
├── run_game.bat            # Easy launcher
├── *.ogg                   # Sound effects
└── requirements.txt        # Dependencies
```

**Note**: The executable (`dist/CoinCatcher.exe`) is not included in the repository due to GitHub's 100MB file size limit. Build it locally using `python build_exe.py`.

## 🎮 Game Mechanics

- **Difficulty Scaling**: Speed increases every 3 points (no cap)
- **Life Loss Effects**: Screen shake, particles, louder sounds
- **Smooth Tracking**: Palm-based control with movement smoothing
- **Visual Polish**: Glowing coins, animated UI, particle effects

## � Requirements

- Windows 10/11 (for executable)
- Camera (optional - keyboard controls available)
- Python 3.7+ (for source code)

## 🏆 Perfect for Portfolio

Demonstrates:
- Computer vision integration
- Real-time hand tracking
- Game development with physics
- Cross-platform application packaging
- Modern Python development practices

## 📄 License

MIT License - see LICENSE file for details.