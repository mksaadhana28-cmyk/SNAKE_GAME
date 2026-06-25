
---

# 🐍 main.py

```python
import pygame
import random

pygame.init()

WHITE = (255, 255, 255)
BLACK = (36, 36, 36)
RED = (213, 50, 80)
GREEN = (0, 255, 0)

WIDTH = 600
HEIGHT = 500

icon = pygame.image.load("snakeicon.ico")
pygame.display.set_icon(icon)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

SNAKE_BLOCK = 10
SNAKE_SPEED = 15


def show_score(score):
    font = pygame.font.SysFont("arial", 15)
    text = font.render(f" Score: {score}", True, WHITE)
    screen.blit(text, (0, 0))


def draw_snake(block_size, snake_body):
    for segment in snake_body:
        pygame.draw.rect(
            screen,
            GREEN,
            [segment[0], segment[1], block_size, block_size],
            border_radius=3
        )


def show_message(message, color, size=12):
    font = pygame.font.SysFont("bahnschrift", size)
    text = font.render(message, True, color)
    screen.blit(text, (WIDTH / 8, HEIGHT / 5))


def game_loop():
    game_over = False
    game_close = False

    x = WIDTH / 2
    y = HEIGHT / 2

    x_change = 0
    y_change = 0

    snake_body = []
    snake_length = 1

    food_x = round(
        random.randrange(0, WIDTH - SNAKE_BLOCK) / 10.0
    ) * 10.0

    food_y = round(
        random.randrange(0, HEIGHT - SNAKE_BLOCK) / 10.0
    ) * 10.0

    while not game_over:

        while game_close:

            screen.fill(BLACK)

            show_message(
                "Game Over! Press SPACE to Restart or Q to Quit",
                RED,
                28
            )

            show_score(snake_length - 1)

            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False

                    elif event.key == pygame.K_SPACE:
                        game_loop()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                game_over = True

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_a:
                    x_change = -SNAKE_BLOCK
                    y_change = 0

                elif event.key == pygame.K_d:
                    x_change = SNAKE_BLOCK
                    y_change = 0

                elif event.key == pygame.K_w:
                    y_change = -SNAKE_BLOCK
                    x_change = 0

                elif event.key == pygame.K_s:
                    y_change = SNAKE_BLOCK
                    x_change = 0

        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        x += x_change
        y += y_change

        screen.fill(BLACK)

        pygame.draw.rect(
            screen,
            RED,
            [food_x, food_y, SNAKE_BLOCK, SNAKE_BLOCK]
        )

        snake_head = [x, y]
        snake_body.append(snake_head)

        if len(snake_body) > snake_length:
            del snake_body[0]

        for segment in snake_body[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(SNAKE_BLOCK, snake_body)

        show_score(snake_length - 1)

        pygame.display.update()

        if x == food_x and y == food_y:

            food_x = round(
                random.randrange(0, WIDTH - SNAKE_BLOCK) / 10.0
            ) * 10.0

            food_y = round(
                random.randrange(0, HEIGHT - SNAKE_BLOCK) / 10.0
            ) * 10.0

            snake_length += 1

        clock.tick(SNAKE_SPEED)

    pygame.quit()
    quit()


game_loop()
