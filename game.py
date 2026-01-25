#!/usr/bin/env python3
"""
Simple, reliable coin catcher with smooth hand tracking
"""
import pygame
import random
import cv2
import mediapipe as mp
import sys
import math

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Load sounds (with error handling)
try:
    catch_sound = pygame.mixer.Sound("confirmation_001.ogg")
    miss_sound = pygame.mixer.Sound("click_004.ogg")
    gameover_sound = pygame.mixer.Sound("close_002.ogg")
except:
    catch_sound = miss_sound = gameover_sound = None

W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Coin Catcher - Working Version")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)
small_font = pygame.font.SysFont(None, 24)

# Simple game variables
basket_x = W // 2  # Just use simple x position
coins = []
score = 0
lives = 3
spawn_timer = 0
coin_speed = 4

# Visual effects for life loss
screen_shake_timer = 0
screen_shake_intensity = 0
life_lost_particles = []
life_lost_timer = 0

# Hand tracking setup
hand_tracking_active = False
cap = None
mp_hands = None

# Try to initialize camera
try:
    print("Attempting to initialize camera...")
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("Camera opened successfully")
        # Test camera read
        ret, test_frame = cap.read()
        if ret:
            print("Camera can read frames")
            mp_hands = mp.solutions.hands.Hands(
                max_num_hands=1,
                min_detection_confidence=0.5,  # Lower threshold for better detection
                min_tracking_confidence=0.5
            )
            hand_tracking_active = True
            print("✓ Hand tracking ready!")
        else:
            print("Camera opened but cannot read frames")
    else:
        print("Camera not available - using keyboard only")
except Exception as e:
    print(f"Hand tracking failed: {e}")
    print("Using keyboard controls only")

def spawn_coin():
    coins.append({'x': random.randint(20, W-20), 'y': -30})

def play_sound(sound, volume=1.0):
    if sound:
        try:
            sound.set_volume(volume)
            sound.play()
        except:
            pass

def create_life_lost_particles():
    """Create dramatic red particles when life is lost"""
    global life_lost_particles
    # Create many red particles spreading from center
    for _ in range(30):
        x = W // 2 + random.randint(-100, 100)
        y = H // 2 + random.randint(-100, 100)
        vel_x = random.uniform(-8, 8)
        vel_y = random.uniform(-8, 8)
        life_lost_particles.append({
            'x': x, 'y': y, 'vel_x': vel_x, 'vel_y': vel_y,
            'life': 60, 'max_life': 60
        })

def update_life_lost_effects():
    """Update visual effects for life loss"""
    global screen_shake_timer, screen_shake_intensity, life_lost_timer
    
    # Update screen shake
    if screen_shake_timer > 0:
        screen_shake_timer -= 1
        screen_shake_intensity = max(0, screen_shake_intensity - 1)
    
    # Update life lost timer
    if life_lost_timer > 0:
        life_lost_timer -= 1
    
    # Update particles
    for particle in life_lost_particles[:]:
        particle['x'] += particle['vel_x']
        particle['y'] += particle['vel_y']
        particle['vel_y'] += 0.3  # Gravity
        particle['life'] -= 1
        
        if particle['life'] <= 0:
            life_lost_particles.remove(particle)

def draw_life_lost_effects(surface):
    """Draw dramatic visual effects for life loss"""
    # Draw particles
    for particle in life_lost_particles:
        alpha = int(255 * (particle['life'] / particle['max_life']))
        size = max(1, int(6 * (particle['life'] / particle['max_life'])))
        
        # Red explosion particles
        color = (255, max(0, 100 - (60 - particle['life']) * 3), 0)
        pygame.draw.circle(surface, color, (int(particle['x']), int(particle['y'])), size)
    
    # Screen flash effect when life is lost
    if life_lost_timer > 0:
        flash_alpha = int(100 * (life_lost_timer / 30))
        flash_surface = pygame.Surface((W, H), pygame.SRCALPHA)
        flash_surface.fill((255, 0, 0, flash_alpha))
        surface.blit(flash_surface, (0, 0))

# Main game loop
running = True
game_over = False

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # Hand tracking (simple and direct)
        if hand_tracking_active and cap and cap.isOpened():
            ret, frame = cap.read()
            if ret:
                frame = cv2.flip(frame, 1)
                try:
                    results = mp_hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                    if results.multi_hand_landmarks:
                        hand = results.multi_hand_landmarks[0]
                        # Get palm position (landmark 9)
                        palm_x = hand.landmark[9].x
                        # Convert to screen coordinates with smoothing
                        target_x = int(palm_x * W)
                        # Simple smoothing - basket follows hand directly but smoothly
                        basket_x = int(0.8 * basket_x + 0.2 * target_x)
                        # Keep in bounds
                        basket_x = max(50, min(W-50, basket_x))
                        # Debug: uncomment to see hand tracking
                        # print(f"Hand detected at {palm_x:.2f}, basket at {basket_x}")
                except Exception as e:
                    print(f"Hand tracking error: {e}")  # Show errors for debugging

        # Keyboard controls (always available)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and basket_x > 50:
            basket_x -= 8
        if keys[pygame.K_RIGHT] and basket_x < W - 50:
            basket_x += 8

        # Spawn coins
        spawn_timer += 1
        if spawn_timer > 45:  # Every 0.75 seconds
            spawn_coin()
            spawn_timer = 0

        # Update coins
        for coin in coins[:]:
            coin['y'] += coin_speed
            
            # Check collision with basket
            coin_rect = pygame.Rect(coin['x'] - 15, coin['y'] - 15, 30, 30)
            basket_rect = pygame.Rect(basket_x - 50, H - 60, 100, 30)
            
            if coin_rect.colliderect(basket_rect):
                coins.remove(coin)
                score += 1
                play_sound(catch_sound, 0.7)  # Normal volume for catching
            elif coin['y'] > H:
                coins.remove(coin)
                lives -= 1
                
                # Dramatic effects when losing a life
                play_sound(miss_sound, 1.5)  # Louder miss sound
                screen_shake_timer = 20  # Longer shake
                screen_shake_intensity = 8  # Stronger shake
                create_life_lost_particles()  # Red explosion particles
                life_lost_timer = 30  # Screen flash duration
                
                if lives <= 0:
                    game_over = True
                    play_sound(gameover_sound, 1.2)  # Loud game over sound

        # Increase difficulty continuously - speed increases over time
        if score > 0:
            # Speed increases every 3 points, no maximum limit
            new_speed = 4 + (score // 3) * 0.5
            coin_speed = min(15, new_speed)  # Cap at reasonable maximum for playability

    # Update visual effects
    update_life_lost_effects()

    # Draw everything with screen shake
    shake_x = shake_y = 0
    if screen_shake_timer > 0:
        shake_x = random.randint(-screen_shake_intensity, screen_shake_intensity)
        shake_y = random.randint(-screen_shake_intensity, screen_shake_intensity)
    
    # Create surface for shake effect
    if shake_x != 0 or shake_y != 0:
        temp_surface = pygame.Surface((W, H))
        draw_surface = temp_surface
        draw_surface.fill((20, 20, 50))
    else:
        draw_surface = screen
        draw_surface.fill((20, 20, 50))
    
    # Draw coins
    for coin in coins:
        pygame.draw.circle(draw_surface, (255, 223, 0), (int(coin['x']), int(coin['y'])), 15)
        # Add glow
        pygame.draw.circle(draw_surface, (255, 255, 150), (int(coin['x']), int(coin['y'])), 10)

    # Draw basket
    basket_rect = pygame.Rect(basket_x - 50, H - 60, 100, 30)
    pygame.draw.rect(draw_surface, (0, 200, 255), basket_rect, border_radius=8)
    pygame.draw.rect(draw_surface, (100, 230, 255), (basket_x - 40, H - 55, 80, 20), border_radius=6)

    # Draw life lost effects (particles and screen flash)
    draw_life_lost_effects(draw_surface)

    # Draw UI with proper spacing
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
    speed_text = small_font.render(f"Speed: {coin_speed:.1f}", True, (255, 255, 0))
    
    # Position texts with no overlap
    draw_surface.blit(score_text, (10, 10))           # Top left
    draw_surface.blit(lives_text, (W - 120, 10))      # Top right  
    draw_surface.blit(speed_text, (10, 45))           # Second line, left side

    # Status message (fix overlapping text at bottom)
    if hand_tracking_active:
        status_text = small_font.render("Hand Tracking: ON", True, (0, 255, 0))
    else:
        status_text = small_font.render("Keyboard: Use Arrow Keys", True, (255, 255, 0))
    draw_surface.blit(status_text, (10, H - 25))  # Moved up slightly
    
    # Apply screen shake
    if shake_x != 0 or shake_y != 0:
        screen.fill((0, 0, 0))
        screen.blit(temp_surface, (shake_x, shake_y))
    elif draw_surface != screen:
        screen.blit(draw_surface, (0, 0))

    # Game over screen
    if game_over:
        overlay = pygame.Surface((W, H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        
        game_over_text = font.render("GAME OVER", True, (255, 0, 0))
        final_score_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
        restart_text = small_font.render("Press SPACE to play again or ESC to exit", True, (200, 200, 200))
        
        screen.blit(game_over_text, (W//2 - game_over_text.get_width()//2, H//2 - 60))
        screen.blit(final_score_text, (W//2 - final_score_text.get_width()//2, H//2 - 20))
        screen.blit(restart_text, (W//2 - restart_text.get_width()//2, H//2 + 20))
        
        # Handle restart
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            # Reset game
            coins.clear()
            score = 0
            lives = 3
            coin_speed = 4
            game_over = False
            # Reset visual effects
            life_lost_particles.clear()
            screen_shake_timer = 0
            screen_shake_intensity = 0
            life_lost_timer = 0
        elif keys[pygame.K_ESCAPE]:
            running = False

    pygame.display.flip()
    clock.tick(60)

# Cleanup
if cap:
    cap.release()
pygame.quit()
print("Game ended")