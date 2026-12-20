import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Grow the Snake")

clock = pygame.time.Clock()

# defining grid size
cell_size = 40
grid_width = 800 // cell_size
grid_height = 600 // cell_size

# defining snake list
snake = [(10, 7), (9, 7), (8, 7)]

# defining apple
xapple = random.randint(0, grid_width - 1)
yapple = random.randint(0, grid_height - 1)
apple = (xapple, yapple)

direction = (1, 0)  # initial direction moves right
new_direction = direction

while apple in snake:
    xapple = random.randint(0, grid_width - 1)
    yapple = random.randint(0, grid_height - 1)
    apple = (xapple, yapple)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                new_direction = (0, -1)

            elif event.key == pygame.K_DOWN:
                new_direction = (0, 1)

            elif event.key == pygame.K_LEFT:
                new_direction = (-1, 0)

            elif event.key == pygame.K_RIGHT:
                new_direction = (1, 0)

    # prevent snake from reversing
    if new_direction != (-direction[0], -direction[1]):
        direction = new_direction

    # calculate new head
    if len(snake) < grid_width * grid_height:
        new_head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        # wall collision
        collision = False

        if new_head[0] < 0 or new_head[0] >= grid_width:
            collision = True

        if new_head[1] < 0 or new_head[1] >= grid_height:
            collision = True

        # self-collision
        # if snake eats apple, check for all segments since tail stays, and head increases
        # if snake doesnt eat apple, tail coordinate is removed, so body_to_check checks only body excluding tail
        # because maybe the new_head wants to go to the coordinate where the tail was, but once the snake moves that spot is empty

        if new_head == apple:
            body_to_check = snake
        else:
            body_to_check = snake[:-1]

        for segment in body_to_check:
            if new_head == segment:
                collision = True

        # restart after collision
        if collision:
            snake = [(10, 7), (9, 7), (8, 7)]
            direction = (1, 0)
            new_direction = direction

            xapple = random.randint(0, grid_width - 1)
            yapple = random.randint(0, grid_height - 1)
            apple = (xapple, yapple)

            while apple in snake:
                xapple = random.randint(0, grid_width - 1)
                yapple = random.randint(0, grid_height - 1)
                apple = (xapple, yapple)

        else:
            # apple eating and snake growing
            if new_head == apple:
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

    screen.fill((0, 0, 0))

    # grid lines
    for x in range(0, 800, cell_size):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, 600))

    for y in range(0, 600, cell_size):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (800, y))

    # draw apple
    if len(snake) < grid_width * grid_height:
        pygame.draw.rect(
            screen, (255, 0, 0),
            pygame.Rect(apple[0] * cell_size, apple[1] * cell_size, cell_size, cell_size)
        )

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