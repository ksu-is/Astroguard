import math
from pathlib import Path
import random

import pygame
from pygame import mixer

BASE_DIR = Path(__file__).resolve().parent


def load_image(filename: str, size: tuple[int, int], fallback_color: tuple[int, int, int]) -> pygame.Surface:
    file_path = BASE_DIR / filename
    if file_path.exists():
        image = pygame.image.load(str(file_path))
        return image.convert_alpha() if image.get_alpha() or file_path.suffix.lower() == ".png" else image.convert()

    surface = pygame.Surface(size, pygame.SRCALPHA)
    surface.fill(fallback_color)
    return surface


def load_font(filename: str, size: int) -> pygame.font.Font:
    file_path = BASE_DIR / filename
    if file_path.exists():
        return pygame.font.Font(str(file_path), size)
    return pygame.font.SysFont(None, size)


def load_sound(filename: str) -> mixer.Sound | None:
    file_path = BASE_DIR / filename
    if file_path.exists():
        return mixer.Sound(str(file_path))
    return None


# Initialize Pygame and audio mixer
pygame.init()
try:
    mixer.init()
    audio_ready = True
except pygame.error:
    audio_ready = False

# Create the screen
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# Background
background = load_image("background.png", (SCREEN_WIDTH, SCREEN_HEIGHT), (12, 15, 35))
if background.get_size() != (SCREEN_WIDTH, SCREEN_HEIGHT):
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Background music
bg_music_path = BASE_DIR / "background.wav"
if audio_ready and bg_music_path.exists():
    mixer.music.load(str(bg_music_path))
    mixer.music.play(-1)

# Caption and Icon
pygame.display.set_caption("Space Invader")
icon = load_image("ufo.png", (32, 32), (120, 220, 255))
pygame.display.set_icon(icon)

# Player
playerImg = load_image("player.png", (64, 64), (70, 200, 255))
playerX = 370.0
playerY = 480.0
playerX_change = 0.0

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for _ in range(num_of_enemies):
    enemyImg.append(load_image("enemy.png", (64, 64), (255, 90, 90)))
    enemyX.append(float(random.randint(0, 736)))
    enemyY.append(float(random.randint(50, 150)))
    enemyX_change.append(4.0)
    enemyY_change.append(40.0)

# Bullet
# "ready" -> not visible on screen
# "fire"  -> currently moving upward
bulletImg = load_image("bullet.png", (32, 32), (255, 230, 80))
bulletX = 0.0
bulletY = 480.0
bulletY_change = 10.0
bullet_state = "ready"

# Sound effects
laser_sound = load_sound("laser.wav") if audio_ready else None
explosion_sound = load_sound("explosion.wav") if audio_ready else None

# Score
score_value = 0
font = load_font("freesansbold.ttf", 32)
textX = 10
textY = 10

# Game Over
over_font = load_font("freesansbold.ttf", 64)


def show_score(x: int, y: int) -> None:
    score = font.render(f"Score : {score_value}", True, (255, 255, 255))
    screen.blit(score, (x, y))


def game_over_text() -> None:
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))


def player(x: float, y: float) -> None:
    screen.blit(playerImg, (x, y))


def enemy(x: float, y: float, index: int) -> None:
    screen.blit(enemyImg[index], (x, y))


def fire_bullet(x: float, y: float) -> None:
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))


def is_collision(ex: float, ey: float, bx: float, by: float) -> bool:
    distance = math.hypot(ex - bx, ey - by)
    return distance < 27


# Game Loop
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5.0
            elif event.key == pygame.K_RIGHT:
                playerX_change = 5.0
            elif event.key == pygame.K_SPACE and bullet_state == "ready":
                if laser_sound is not None:
                    laser_sound.play()
                bulletX = playerX
                bulletY = 480.0
                fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                playerX_change = 0.0

    # Player movement and screen bounds
    playerX += playerX_change
    if playerX <= 0:
        playerX = 0.0
    elif playerX >= 736:
        playerX = 736.0

    # Enemy movement, collision, and game over check
    for i in range(num_of_enemies):
        if enemyY[i] > 440:
            for j in range(num_of_enemies):
                enemyY[j] = 2000.0
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = 4.0
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736:
            enemyX_change[i] = -4.0
            enemyY[i] += enemyY_change[i]

        if bullet_state == "fire" and is_collision(enemyX[i], enemyY[i], bulletX, bulletY):
            if explosion_sound is not None:
                explosion_sound.play()
            bulletY = 480.0
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = float(random.randint(0, 736))
            enemyY[i] = float(random.randint(50, 150))

        enemy(enemyX[i], enemyY[i], i)

    # Bullet movement
    if bulletY <= 0:
        bulletY = 480.0
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
