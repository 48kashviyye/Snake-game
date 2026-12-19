import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Grow the Snake")

clock = pygame.time.Clock()

# defining grid size
cell_size = 20
grid_width = 800 // cell_size
grid_height = 600 // cell_size

score = 0

# defining snake list
snake = [(20, 15), (19, 15), (18, 15)]

# defining apple
xapple = random.randint(0, grid_width - 1)
yapple = random.randint(0, grid_height - 1)
apple = (xapple, yapple)

while apple in snake:
    xapple = random.randint(0, grid_width - 1)
    yapple = random.randint(0, grid_height - 1)
    apple = (xapple, yapple)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill((0, 0, 0))

    # grid lines
    for x in range(0, 800, cell_size):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, 600))

    for y in range(0, 600, cell_size):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (800, y))

    # draw apple
    pygame.draw.rect(
        screen, (255, 0, 0),
        pygame.Rect(apple[0] * cell_size, apple[1] * cell_size, cell_size, cell_size)
    )

    # calculate new head
    new_head = (snake[0][0] + 1, snake[0][1])

    # apple eating and snake growing
    if new_head == apple:
        score += 50
        snake.insert(0, new_head)

        xapple = random.randint(0, grid_width - 1)
        yapple = random.randint(0, grid_height - 1)
        apple = (xapple, yapple)

        while apple in snake:
            xapple = random.randint(0, grid_width - 1)
            yapple = random.randint(0, grid_height - 1)
            apple = (xapple, yapple)

    else:
        snake.insert(0, new_head)
        snake.pop()

    # draw snake
    for segment in snake:
        pygame.draw.rect(
            screen, (0, 255, 0),
            pygame.Rect(
                segment[0] * cell_size,
                segment[1] * cell_size,
                cell_size,
                cell_size
            )
        )

    pygame.display.flip()
    clock.tick(8)

pygame.quit()
