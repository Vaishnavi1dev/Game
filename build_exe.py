# build_exe.py - Script to create executable
import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✓ PyInstaller already installed")
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✓ PyInstaller installed")

def build_executable():
    """Build the executable"""
    print("Building executable...")
    
    # PyInstaller command with options
    cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable file
        "--windowed",                   # No console window
        "--name=CoinCatcher",           # Executable name
        "--add-data=*.ogg;.",          # Include sound files
        "--icon=NONE",                  # No icon (you can add one later)
        "game.py"
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("\n✓ Build successful!")
        print("📁 Executable created in: dist/CoinCatcher.exe")
        print("📦 You can distribute the entire 'dist' folder")
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    print("🎮 Coin Catcher - Executable Builder")
    print("=" * 40)
    
    install_pyinstaller()
    
    if build_executable():
        print("\n🚀 Ready to deploy!")
        print("Share the 'dist' folder with others to play your game!")
    else:
        print("\n❌ Build failed. Check the error messages above.")