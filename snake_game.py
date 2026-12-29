import pygame
import random
pygame.init()

screen = pygame.display.set_mode((600, 400))

pygame.display.set_caption("Snake Game")

running = True

CELL_SIZE = 20

snake_x = 100
snake_y = 100
snake_body = [ 
    [100, 100],
    [80, 100],
    [60, 100]
]

radius = CELL_SIZE // 2

food_x = random.randrange(0, 600, CELL_SIZE)
food_y = random.randrange(0, 400, CELL_SIZE)


velocity_x = 0
velocity_y = 0

clock = pygame.time.Clock()






while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

  
    center = (snake_x + radius, snake_y + radius)

  
    screen.fill((0, 0, 0))

    for segment in snake_body:
        centre = (segment[0] + radius, segment[1] + radius)
        pygame.draw.circle(screen, (0,255,0), centre, radius)
  
    pygame.draw.rect(screen, (255, 0, 0), (food_x, food_y, CELL_SIZE, CELL_SIZE))

    pygame.display.flip()
  
    clock.tick(20)

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RIGHT:
            velocity_x = 10
            velocity_y = 0
        elif event.key == pygame.K_LEFT:
            velocity_x = -10
            velocity_y = 0
        elif event.key == pygame.K_UP:
            velocity_x = 0
            velocity_y = -10
        elif event.key == pygame.K_DOWN:
            velocity_x = 0
            velocity_y = 10

    for i in range(len(snake_body) -1, 0, -1):
        snake_body[i] = snake_body[i-1].copy()

    snake_body[0][0] += velocity_x
    snake_body[0][1] += velocity_y

    if snake_body[0][0] < 0 or snake_body[0][0] > 580 or snake_body[0][1] < 0 or snake_body[0][1] > 380:
        running = False 



pygame.quit()



