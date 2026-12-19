import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong - 2 Players")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GREEN = (0, 255, 120)

font = pygame.font.SysFont("Arial", 40)
small_font = pygame.font.SysFont("Arial", 25)

# Ракетки
paddle1 = pygame.Rect(30, 250, 15, 100)
paddle2 = pygame.Rect(855, 250, 15, 100)

# М'яч
ball = pygame.Rect(440, 290, 20, 20)

ball_speed_x = random.choice([-5, 5])
ball_speed_y = random.choice([-4, 4])

speed = 7
score1 = 0
score2 = 0

def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH // 2, HEIGHT // 2)
    ball_speed_x = random.choice([-5, 5])
    ball_speed_y = random.choice([-4, 4])

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r:
                score1 = 0
                score2 = 0
                reset_ball()

    keys = pygame.key.get_pressed()

    # Рух першого гравця
    if keys[pygame.K_w] and paddle1.top > 0:
        paddle1.y -= speed
    if keys[pygame.K_s] and paddle1.bottom < HEIGHT:
        paddle1.y += speed

    # Рух другого гравця
    if keys[pygame.K_UP] and paddle2.top > 0:
        paddle2.y -= speed
    if keys[pygame.K_DOWN] and paddle2.bottom < HEIGHT:
        paddle2.y += speed

    # Рух м'яча
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Відскок від стін
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # Відскок від ракеток
    if ball.colliderect(paddle1) and ball_speed_x < 0:
        ball_speed_x *= -1

    if ball.colliderect(paddle2) and ball_speed_x > 0:
        ball_speed_x *= -1

    # Очки
    if ball.left <= 0:
        score2 += 1
        reset_ball()

    if ball.right >= WIDTH:
        score1 += 1
        reset_ball()

    # Малювання
    screen.fill(BLACK)

    pygame.draw.rect(screen, WHITE, paddle1)
    pygame.draw.rect(screen, WHITE, paddle2)
    pygame.draw.ellipse(screen, GREEN, ball)

    # Центральна лінія
    pygame.draw.line(
        screen, WHITE,
        (WIDTH // 2, 0),
        (WIDTH // 2, HEIGHT),
        2
    )

    # Рахунок
    score_text = font.render(
        f"{score1}       {score2}", True, WHITE
    )
    screen.blit(score_text, (WIDTH // 2 - 100, 20))

    # Підказки
    text1 = small_font.render("Гравець 1: W / S", True, WHITE)
    text2 = small_font.render("Гравець 2: UP / DOWN", True, WHITE)

    screen.blit(text1, (30, HEIGHT - 35))
    screen.blit(text2, (WIDTH - 260, HEIGHT - 35))

    pygame.display.flip()

pygame.quit()
sys.exit()
