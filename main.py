import random

import pygame

# Customize these settings.
GRID = (30, 20)
CELL_SIZE = 20
SPEED = 5
WINDOW_TITLE = "Snake"
BACKGROUND = (18, 18, 18)
SNAKE = (70, 200, 90)
HEAD = (240, 240, 240)
FOOD = (230, 60, 70)

WIDTH, HEIGHT = GRID[0] * CELL_SIZE, GRID[1] * CELL_SIZE
KEYS = {
    pygame.K_UP: (0, -1), pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0),
}


def new_food(snake):
    free = [(x, y) for x in range(GRID[0]) for y in range(GRID[1]) if (x, y) not in snake]
    return random.choice(free) if free else None


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()
    font, big_font = pygame.font.Font(None, 30), pygame.font.Font(None, 42)
    start = (GRID[0] // 2, GRID[1] // 2)
    snake, direction, score = [start], (1, 0), 0
    food = new_food(snake)
    game_over = won = False
    running = True

    while running:
        turned = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            ):
                running = False
            elif event.type == pygame.KEYDOWN:
                if game_over and event.key == pygame.K_r:
                    snake, direction, food, score = [start], (1, 0), new_food([start]), 0
                    game_over = won = False
                elif not game_over and not turned:
                    move = KEYS.get(event.key)
                    if move and move != (-direction[0], -direction[1]):
                        direction, turned = move, True

        if not game_over:
            head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
            eating = head == food
            if (
                not 0 <= head[0] < GRID[0] or not 0 <= head[1] < GRID[1]
                or head in (snake if eating else snake[:-1])
            ):
                game_over = True
            else:
                snake.insert(0, head)
                if eating:
                    score += 1
                    food = new_food(snake)
                    if food is None:
                        game_over = won = True
                else:
                    snake.pop()

        screen.fill(BACKGROUND)
        if food:
            pygame.draw.circle(
                screen, FOOD, (food[0] * CELL_SIZE + CELL_SIZE // 2,
                               food[1] * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE // 2 - 1
            )
        for i, (x, y) in enumerate(snake):
            pygame.draw.rect(screen, HEAD if i == 0 else SNAKE,
                             (x * CELL_SIZE + 1, y * CELL_SIZE + 1,
                              CELL_SIZE - 2, CELL_SIZE - 2), border_radius=4)
        screen.blit(font.render(f"Score: {score}", True, HEAD), (8, 8))

        if game_over:
            title = big_font.render("You win!" if won else "Game over", True, HEAD)
            prompt = font.render("R: restart   Esc: quit", True, HEAD)
            screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
            screen.blit(prompt, prompt.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))

        pygame.display.flip()
        clock.tick(SPEED)

    pygame.quit()


if __name__ == "__main__":
    main()
