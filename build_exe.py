# build_exe.py - Script to create executable with MediaPipe support
import subprocess
import sys
import os
import site

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✓ PyInstaller already installed")
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✓ PyInstaller installed")

def find_mediapipe_path():
    """Find MediaPipe installation path"""
    try:
        import mediapipe
        mp_path = os.path.dirname(mediapipe.__file__)
        print(f"✓ MediaPipe found at: {mp_path}")
        return mp_path
    except ImportError:
        print("❌ MediaPipe not found")
        return None

def build_executable():
    """Build the executable with MediaPipe support"""
    print("Building executable with MediaPipe support...")
    
    # Find MediaPipe path
    mp_path = find_mediapipe_path()
    if not mp_path:
        print("❌ Cannot build without MediaPipe")
        return False
    
    # PyInstaller command with MediaPipe support
    cmd = [
        sys.executable, "-m", "PyInstaller",  # Use Python module approach
        "--onefile",                    # Single executable file
        "--windowed",                   # No console window
        "--name=CoinCatcher",           # Executable name
        "--add-data=*.ogg;.",          # Include sound files
        f"--add-data={mp_path};mediapipe",  # Include MediaPipe data
        "--hidden-import=mediapipe",    # Ensure MediaPipe is included
        "--hidden-import=cv2",          # Ensure OpenCV is included
        "--hidden-import=numpy",        # Ensure NumPy is included
        "--collect-all=mediapipe",      # Collect all MediaPipe files
        "--clean",                      # Clean previous builds
        "game.py"
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("\n✓ Build successful!")
        print("📁 Executable created in: dist/CoinCatcher.exe")
        print("📦 You can distribute the entire 'dist' folder")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False

if __name__ == "__main__":
    print("🎮 Coin Catcher - Executable Builder (MediaPipe Fixed)")
    print("=" * 50)
    
    install_pyinstaller()
    
    if build_executable():
        print("\n🚀 Ready to deploy!")
        print("✅ MediaPipe hand tracking should now work in the executable!")
        print("Share the 'dist' folder with others to play your game!")
    else:
        print("\n❌ Build failed. Check the error messages above.")