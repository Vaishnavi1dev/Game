# coin_catcher_ml.py
import pygame, random, cv2, mediapipe as mp, sys

# ---------- 1. initialisation ----------
pygame.init()
pygame.mixer.init()
catch_sound     = pygame.mixer.Sound("confirmation_001.ogg")
miss_sound      = pygame.mixer.Sound("click_004.ogg")
gameover_sound  = pygame.mixer.Sound("close_002.ogg")
 

W, H = 800, 600
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Coin Catcher – Hand Control")
clock = pygame.time.Clock()
font  = pygame.font.SysFont(None, 32)

basket = pygame.Rect(W//2 - 50, H - 60, 100, 30)
coins, spawn_timer, score, lives= [], 0, 0, 3
game_over = False
coin_speed = 5
difficulty_timer = 0

# MediaPipe webcam pipeline
cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands.Hands(max_num_hands=1)
palm_landmark_idx = 9                         # landmark for palm centre

def spawn_coin():
    coins.append(pygame.Rect(random.randint(20, W-20), -30, 30, 30))

# ---------- 2. main loop ----------
running = True
while running:
    # a) ---------------- event queue ----------------
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    # b) ------------- hand‑tracking frame ------------
    ret, frame = cap.read()
    if not ret:
        print("❌  Webcam read failed.", file=sys.stderr)
        break

    frame = cv2.flip(frame, 1)                          # mirror view
    res   = mp_hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    if res.multi_hand_landmarks:
        hand = res.multi_hand_landmarks[0]
        x_norm = hand.landmark[palm_landmark_idx].x     # 0‑1
        
        target_x = int(x_norm * W)
        basket.centerx = int(0.8 * basket.centerx + 0.2 * target_x)

    # fallback keyboard (keep for debugging)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  basket.x -= 8
    if keys[pygame.K_RIGHT]: basket.x += 8
    basket.clamp_ip(screen.get_rect())

    # c) ----------------- game logic -----------------
    spawn_timer += 1
    if spawn_timer > 40: spawn_coin(); spawn_timer = 0
    for c in coins[:]:
        c.y  += coin_speed

        if c.colliderect(basket):
            coins.remove(c)
            score += 1
            catch_sound.play()
        elif c.y > H:
            coins.remove(c)
            lives-=1
            miss_sound.play()
            if lives == 0:
                game_over=True
    
    difficulty_timer += 1
    if difficulty_timer > 600:   # every ~10 seconds
        coin_speed += 1
        difficulty_timer = 0

    # d) ------------------ drawing -------------------
    screen.fill((15, 15, 40))
    for c in coins: pygame.draw.circle(screen, (255, 223, 0), c.center, 15)
    pygame.draw.rect(screen, (0, 200, 255), basket, border_radius=8)
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))
    screen.blit(font.render(f"Lives: {lives}", True, (255,255,255)), (W - 120, 10))

    pygame.display.flip()
    if game_over:
        gameover_sound.play()
        msg = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(msg, (W//2 - msg.get_width()//2, H//2))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False

    clock.tick(60)

# ---------- 3. cleanup ----------
cap.release()
pygame.quit()
