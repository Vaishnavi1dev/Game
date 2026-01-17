# coin_catcher_ml_smooth.py
import pygame, random, cv2, mediapipe as mp, sys, math

# ---------- 1. initialisation ----------
pygame.init()
pygame.mixer.init()
catch_sound     = pygame.mixer.Sound("confirmation_001.ogg")
miss_sound      = pygame.mixer.Sound("click_004.ogg")
gameover_sound  = pygame.mixer.Sound("close_002.ogg")

W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Coin Catcher – Hand Control (Smooth)")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)
small_font = pygame.font.SysFont(None, 24)

# Enhanced coin class for smooth animations
class Coin:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.rotation = 0
        self.scale = 1.0
        self.pulse = 0
        self.collected = False
        self.collect_animation = 0
        
    def update(self):
        if not self.collected:
            self.rect.y += coin_speed
            self.rotation += 3
            self.pulse += 0.1
            self.scale = 1.0 + math.sin(self.pulse) * 0.1
        else:
            self.collect_animation += 0.2
            self.scale = max(0, 1.5 - self.collect_animation)
            
    def draw(self, surface):
        if self.scale > 0:
            # Calculate scaled size
            size = int(15 * self.scale)
            if size > 0:
                # Create coin with glow effect
                glow_size = size + 5
                glow_surf = pygame.Surface((glow_size * 2, glow_size * 2), pygame.SRCALPHA)
                pygame.draw.circle(glow_surf, (255, 223, 0, 50), (glow_size, glow_size), glow_size)
                surface.blit(glow_surf, (self.rect.centerx - glow_size, self.rect.centery - glow_size))
                
                # Main coin
                pygame.draw.circle(surface, (255, 223, 0), self.rect.center, size)
                pygame.draw.circle(surface, (255, 255, 150), self.rect.center, max(1, size - 3))

# Particle system for visual effects
class Particle:
    def __init__(self, x, y, color, velocity, lifetime):
        self.x = x
        self.y = y
        self.color = color
        self.velocity = velocity
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        
    def update(self):
        self.x += self.velocity[0]
        self.y += self.velocity[1]
        self.lifetime -= 1
        
    def draw(self, surface):
        if self.lifetime > 0:
            alpha = int(255 * (self.lifetime / self.max_lifetime))
            color_with_alpha = (*self.color[:3], alpha)
            size = max(1, int(3 * (self.lifetime / self.max_lifetime)))
            
            # Create particle surface with alpha
            particle_surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surf, color_with_alpha, (size, size), size)
            surface.blit(particle_surf, (self.x - size, self.y - size))

# Score animation class
class ScoreAnimation:
    def __init__(self, x, y, text, color):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.lifetime = 60
        self.max_lifetime = 60
        
    def update(self):
        self.y -= 2
        self.lifetime -= 1
        
    def draw(self, surface):
        if self.lifetime > 0:
            alpha = int(255 * (self.lifetime / self.max_lifetime))
            text_surf = small_font.render(self.text, True, self.color)
            text_surf.set_alpha(alpha)
            surface.blit(text_surf, (self.x, self.y))

# Initialize game objects
basket = pygame.Rect(W//2 - 50, H - 60, 100, 30)
basket_target_x = basket.centerx
basket_velocity = 0
basket_smoothing = 0.15

coins = []
spawn_timer, score, lives = 0, 0, 3
game_over = False
coin_speed = 5
difficulty_timer = 0

# Visual effects
particles = []
score_animations = []
background_stars = []
shake_intensity = 0
shake_timer = 0

# Smooth score display
displayed_score = 0.0
score_lerp_speed = 0.15

# Create background stars
for _ in range(50):
    background_stars.append({
        'x': random.randint(0, W),
        'y': random.randint(0, H),
        'speed': random.uniform(0.5, 2.0),
        'brightness': random.randint(100, 255)
    })

# MediaPipe webcam pipeline
cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands.Hands(max_num_hands=1)
palm_landmark_idx = 9

def spawn_coin():
    coins.append(Coin(random.randint(20, W-20), -30))

def create_particles(x, y, color, count=10):
    for _ in range(count):
        velocity = (random.uniform(-3, 3), random.uniform(-5, -1))
        particles.append(Particle(x, y, color, velocity, random.randint(20, 40)))

def update_background():
    for star in background_stars:
        star['y'] += star['speed']
        if star['y'] > H:
            star['y'] = -5
            star['x'] = random.randint(0, W)

def draw_background(surface):
    # Gradient background
    for y in range(H):
        color_intensity = int(15 + (y / H) * 25)
        pygame.draw.line(surface, (color_intensity, color_intensity, color_intensity + 20), (0, y), (W, y))
    
    # Draw stars
    for star in background_stars:
        alpha = star['brightness']
        star_surf = pygame.Surface((2, 2), pygame.SRCALPHA)
        pygame.draw.circle(star_surf, (255, 255, 255, alpha), (1, 1), 1)
        surface.blit(star_surf, (star['x'], star['y']))

def smooth_basket_movement():
    global basket_velocity
    
    # Calculate distance to target
    distance = basket_target_x - basket.centerx
    
    # Apply smooth acceleration/deceleration
    basket_velocity += distance * basket_smoothing
    basket_velocity *= 0.8  # Damping
    
    # Update position
    basket.centerx += basket_velocity
    basket.clamp_ip(screen.get_rect())

def draw_smooth_basket(surface):
    # Basket with gradient and glow
    basket_color = (0, 200, 255)
    
    # Glow effect
    glow_rect = basket.inflate(20, 10)
    glow_surf = pygame.Surface((glow_rect.width, glow_rect.height), pygame.SRCALPHA)
    pygame.draw.rect(glow_surf, (*basket_color, 30), (0, 0, glow_rect.width, glow_rect.height), border_radius=12)
    surface.blit(glow_surf, glow_rect.topleft)
    
    # Main basket
    pygame.draw.rect(surface, basket_color, basket, border_radius=8)
    pygame.draw.rect(surface, (100, 230, 255), basket.inflate(-10, -5), border_radius=6)

def update_smooth_score():
    global displayed_score
    displayed_score += (score - displayed_score) * score_lerp_speed

def apply_screen_shake():
    global shake_intensity, shake_timer
    
    if shake_timer > 0:
        shake_timer -= 1
        offset_x = random.randint(-shake_intensity, shake_intensity)
        offset_y = random.randint(-shake_intensity, shake_intensity)
        return offset_x, offset_y
    return 0, 0

def reset_game():
    global coins, score, lives, game_over, coin_speed, difficulty_timer
    global particles, score_animations, displayed_score, basket_target_x, basket_velocity
    
    # Reset game state
    coins.clear()
    particles.clear()
    score_animations.clear()
    score = 0
    lives = 3
    game_over = False
    coin_speed = 5
    difficulty_timer = 0
    displayed_score = 0.0
    
    # Reset basket position
    basket.centerx = W // 2
    basket_target_x = W // 2
    basket_velocity = 0

# ---------- 2. main loop ----------
running = True
while running:
    dt = clock.tick(60) / 1000.0  # Delta time for smooth animations
    
    # a) ---------------- event queue ----------------
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    # b) ------------- hand‑tracking frame ------------
    ret, frame = cap.read()
    if ret:
        frame = cv2.flip(frame, 1)
        res = mp_hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if res.multi_hand_landmarks:
            hand = res.multi_hand_landmarks[0]
            x_norm = hand.landmark[palm_landmark_idx].x
            basket_target_x = int(x_norm * W)

    # Fallback keyboard controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        basket_target_x = max(50, basket_target_x - 10)
    if keys[pygame.K_RIGHT]:
        basket_target_x = min(W - 50, basket_target_x + 10)

    # c) ----------------- game logic -----------------
    if not game_over:
        # Spawn coins
        spawn_timer += 1
        if spawn_timer > 40:
            spawn_coin()
            spawn_timer = 0

        # Update coins
        for coin in coins[:]:
            coin.update()
            
            if coin.collected:
                if coin.collect_animation > 1.0:
                    coins.remove(coin)
            elif coin.rect.colliderect(basket):
                coin.collected = True
                score += 1
                catch_sound.play()
                create_particles(coin.rect.centerx, coin.rect.centery, (255, 223, 0))
                score_animations.append(ScoreAnimation(coin.rect.centerx, coin.rect.centery, "+1", (0, 255, 0)))
            elif coin.rect.y > H:
                coins.remove(coin)
                lives -= 1
                miss_sound.play()
                shake_intensity = 5
                shake_timer = 10
                create_particles(W//2, H-30, (255, 0, 0), 15)
                score_animations.append(ScoreAnimation(W//2, H-50, "-1 Life", (255, 0, 0)))
                
                if lives == 0:
                    game_over = True
                    gameover_sound.play()

        # Increase difficulty
        difficulty_timer += 1
        if difficulty_timer > 600:
            coin_speed += 0.5
            difficulty_timer = 0

    # Update visual effects
    smooth_basket_movement()
    update_smooth_score()
    update_background()
    
    # Update particles
    particles = [p for p in particles if p.lifetime > 0]
    for particle in particles:
        particle.update()
    
    # Update score animations
    score_animations = [sa for sa in score_animations if sa.lifetime > 0]
    for score_anim in score_animations:
        score_anim.update()

    # d) ------------------ drawing -------------------
    shake_x, shake_y = apply_screen_shake()
    
    # Clear screen and draw background
    draw_background(screen)
    
    # Apply screen shake offset
    if shake_x != 0 or shake_y != 0:
        temp_surface = pygame.Surface((W, H))
        draw_surface = temp_surface
    else:
        draw_surface = screen
    
    if shake_x != 0 or shake_y != 0:
        draw_background(draw_surface)
    
    # Draw coins
    for coin in coins:
        coin.draw(draw_surface)
    
    # Draw basket
    draw_smooth_basket(draw_surface)
    
    # Draw particles
    for particle in particles:
        particle.draw(draw_surface)
    
    # Draw score animations
    for score_anim in score_animations:
        score_anim.draw(draw_surface)
    
    # Draw UI with smooth score
    score_text = font.render(f"Score: {int(displayed_score)}", True, (255, 255, 255))
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
    
    # Add glow to text
    glow_score = font.render(f"Score: {int(displayed_score)}", True, (100, 200, 255))
    glow_lives = font.render(f"Lives: {lives}", True, (255, 100, 100))
    
    draw_surface.blit(glow_score, (12, 12))
    draw_surface.blit(glow_lives, (W - 118, 12))
    draw_surface.blit(score_text, (10, 10))
    draw_surface.blit(lives_text, (W - 120, 10))
    
    # Apply screen shake
    if shake_x != 0 or shake_y != 0:
        screen.fill((0, 0, 0))
        screen.blit(temp_surface, (shake_x, shake_y))
    
    pygame.display.flip()
    
    # Game over screen
    if game_over:
        overlay = pygame.Surface((W, H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        
        game_over_text = font.render("GAME OVER", True, (255, 0, 0))
        final_score_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
        play_again_text = small_font.render("Press SPACE to play again", True, (0, 255, 0))
        exit_text = small_font.render("Press ESC to exit", True, (200, 200, 200))
        
        screen.blit(game_over_text, (W//2 - game_over_text.get_width()//2, H//2 - 80))
        screen.blit(final_score_text, (W//2 - final_score_text.get_width()//2, H//2 - 30))
        screen.blit(play_again_text, (W//2 - play_again_text.get_width()//2, H//2 + 20))
        screen.blit(exit_text, (W//2 - exit_text.get_width()//2, H//2 + 50))
        
        pygame.display.flip()
        
        # Wait for player choice
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    waiting = False
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    # Reset game and continue
                    reset_game()
                    waiting = False

# ---------- 3. cleanup ----------
cap.release()
pygame.quit()