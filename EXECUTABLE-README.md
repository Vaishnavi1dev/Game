# Coin Catcher Game - Executable Version

## 🎮 How to Run

### Option 1: Direct Launch
- Navigate to the `dist` folder
- Double-click `CoinCatcher.exe`

### Option 2: Using Batch File
- Double-click `run_game.bat` in the main folder
- This will show instructions and launch the game

### Option 3: Command Line
```cmd
cd dist
.\CoinCatcher.exe
```

## 🎯 Game Features

### Enhanced Gameplay
- **Hand Tracking**: Move your hand in front of the camera to control the basket
- **Keyboard Controls**: Use LEFT/RIGHT arrow keys as backup
- **Progressive Difficulty**: Speed increases every 3 points (no limit!)
- **Dramatic Effects**: Screen shake, particles, and sound effects when losing lives

### Visual Effects
- Smooth animations and particle effects
- Screen shake on life loss
- Red explosion particles when missing coins
- Glowing coins and polished UI
- Real-time speed indicator

### Audio
- Catch sound when collecting coins
- Miss sound (louder) when losing lives
- Game over sound
- All sounds included in executable

## 🎮 Controls

- **Hand Tracking**: Move your hand left/right in front of camera
- **Keyboard**: LEFT/RIGHT arrow keys
- **Game Over**: SPACE to restart, ESC to exit

## 📋 System Requirements

- Windows 10/11
- Camera (optional, for hand tracking)
- No Python installation required!

## 🔧 Technical Details

- **Size**: ~487MB (includes all dependencies)
- **Framework**: Pygame + OpenCV + MediaPipe
- **Build Tool**: PyInstaller
- **Standalone**: No external dependencies needed

## 🚀 Sharing & Distribution

This executable can be shared with anyone - no Python or additional software installation required!

### For Portfolio/Resume:
- Demonstrates computer vision integration
- Real-time hand tracking implementation
- Game development with physics and effects
- Cross-platform Python application packaging

## 🐛 Troubleshooting

### Camera Issues
- Ensure camera permissions are granted
- Try closing other applications using the camera
- Game works with keyboard controls if camera fails

### Performance
- Game runs at 60 FPS
- If laggy, close other applications
- Hand tracking automatically adjusts for performance

### Audio Issues
- Ensure system volume is on
- Game works silently if audio fails to load

## 📁 File Structure
```
coin-catcher-hand-control/
├── dist/
│   └── CoinCatcher.exe          # Main executable
├── run_game.bat                 # Easy launcher
├── game.py                      # Source code
└── *.ogg                        # Sound files (embedded in exe)
```

Enjoy the game! 🎮✨