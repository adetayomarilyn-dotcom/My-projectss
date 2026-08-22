import math
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

PLAYER1_START_X = 270
PLAYER2_START_X = 470
PLAYER_START_Y = 480

ENEMY_START_MIN = 50
ENEMY_START_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED = 10
COLLISION_DISTANCE = 27
NUMBER_OF_ENEMIES = 13

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invader")

background = pygame.image.load('background.jpg')
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
icon = pygame.image.load('spaceship-removebg-preview.png')
pygame.display.set_icon(icon)

playerImg = pygame.image.load('spaceship-removebg-preview.png')
bulletImg = pygame.image.load('bullet-removebg-preview.png')

pygame.mixer.music.load('Nasa_releases_audio_of_what_a_black_hole_sounds_like.wav')
pygame.mixer.music.play(-1)

laser_sound = pygame.mixer.Sound('Laser_Gun_Sound_Effect_HD_How_to.wav')
explosion_sound = pygame.mixer.Sound('Explosion_meme.wav')

Player1X = PLAYER1_START_X
Player1Y = PLAYER_START_Y
Player1X_change = 0

Player2X = PLAYER2_START_X
Player2Y = PLAYER_START_Y
Player2X_change = 0

enemyImg = []
EnemyX = []
EnemyY = []
EnemyX_change = []
EnemyY_change = []

for i in range(NUMBER_OF_ENEMIES):
    enemyImg.append(pygame.image.load('space_invader1-removebg-preview.png'))
    EnemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    EnemyY.append(random.randint(ENEMY_START_MIN, ENEMY_START_MAX))
    EnemyX_change.append(ENEMY_SPEED_X)
    EnemyY_change.append(ENEMY_SPEED_Y)

bulletX = 0
bulletY = PLAYER_START_Y
bulletX_change = 0
bulletY_change = BULLET_SPEED
bullet_state = "ready"

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10
game_over_font = pygame.font.Font('freesansbold.ttf', 64)

def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

def game_over_text():
    over_text = game_over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

def player(x, y):
    screen.blit(playerImg, (x, y))

def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2)
    return distance < COLLISION_DISTANCE

running = True
game_over = False

while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                Player1X_change = -5
            if event.key == pygame.K_RIGHT:
                Player1X_change = 5
                
            if event.key == pygame.K_a:
                Player2X_change = -5
            if event.key == pygame.K_d:
                Player2X_change = 5
                
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready" and not game_over:
                    laser_sound.play()
                    bulletX = Player1X
                    fire_bullet(bulletX, bulletY)
                    
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                Player1X_change = 0
            if event.key == pygame.K_a or event.key == pygame.K_d:
                Player2X_change = 0

    if game_over:
        game_over_text()
        pygame.display.update()
        continue

    Player1X += Player1X_change
    Player1X = max(0, min(Player1X, SCREEN_WIDTH - 64))

    Player2X += Player2X_change
    Player2X = max(0, min(Player2X, SCREEN_WIDTH - 64))
    
    for i in range(NUMBER_OF_ENEMIES):
        if EnemyY[i] > 440:
            game_over = True
            break
            
        EnemyX[i] += EnemyX_change[i]
        if EnemyX[i] <= 0 or EnemyX[i] >= SCREEN_WIDTH - 64:
            EnemyX_change[i] *= -1
            EnemyY[i] += EnemyY_change[i]
            
        if isCollision(EnemyX[i], EnemyY[i], bulletX, bulletY):
            explosion_sound.play()
            bulletY = PLAYER_START_Y
            bullet_state = "ready"
            score_value += 1
            EnemyX[i] = random.randint(0, SCREEN_WIDTH - 64)
            EnemyY[i] = random.randint(ENEMY_START_MIN, ENEMY_START_MAX)
            
        enemy(EnemyX[i], EnemyY[i], i)

    if bulletY <= 0:
        bulletY = PLAYER_START_Y
        bullet_state = "ready"
        
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    player(Player1X, Player1Y)
    player(Player2X, Player2Y)
    show_score(textX, textY)
    
    pygame.display.update()
