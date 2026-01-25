@echo off
echo Starting Coin Catcher Game...
echo.
echo Controls:
echo - Use your hand in front of the camera to move the basket
echo - Or use LEFT/RIGHT arrow keys
echo - Catch the falling coins to score points
echo - Speed increases as you score more points
echo - Press SPACE to restart when game over
echo.
pause
cd /d "%~dp0"
dist\CoinCatcher.exe
pause