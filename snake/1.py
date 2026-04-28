import pygame
import random

pygame.init()

ds = pygame.display.set_mode((600, 620))
pygame.display.set_caption("Змейка")
cl = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

C = 20

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

snake = [(300, 300), (280, 300), (260, 300)]
direction = (C, 0)
score = 0
level = 1
speed = 8
food_count = 0

def new_food():
    while True:
        x = random.randrange(20, 580, C)
        y = random.randrange(60, 580, C)
        if (x, y) not in snake:
            return x, y

fx, fy = new_food()
f_timer=5000
f_time=pygame.time.get_ticks()

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, C):
                direction = (0, -C)
            if event.key == pygame.K_DOWN and direction != (0, -C):
                direction = (0, C)
            if event.key == pygame.K_LEFT and direction != (C, 0):
                direction = (-C, 0)
            if event.key == pygame.K_RIGHT and direction != (-C, 0):
                direction = (C, 0)

    head_x = snake[0][0] + direction[0]
    head_y = snake[0][1] + direction[1]
    new_head = (head_x, head_y)

    if head_x < 20 or head_x >= 580 or head_y < 60 or head_y >= 580:
        break

    if new_head in snake:
        break

    snake.insert(0, new_head)

    if new_head == (fx, fy):
        pp=random.randint(1,3)
        score += pp
        food_count += 1
        fx, fy = new_food()
        f_time=pygame.time.get_ticks()

        if food_count % 3 == 0:
            level += 1
            speed += 2
    else:
        snake.pop()

    ds.fill(BLACK)

    now=pygame.time.get_ticks()
    t_left=f_timer-(now-f_time)

    if t_left <=0:
        fx,fy=new_food()
        f_time=pygame.time.get_ticks()

    pygame.draw.rect(ds, GRAY, (0, 40, 600, 20))    
    pygame.draw.rect(ds, GRAY, (0, 580, 600, 20))   
    pygame.draw.rect(ds, GRAY, (0, 40, 20, 580))     
    pygame.draw.rect(ds, GRAY, (580, 40, 20, 580))   

    for i, (x, y) in enumerate(snake):
        color = (0, 255, 0) if i == 0 else (0, 180, 0)
        pygame.draw.rect(ds, color, (x, y, C, C))

    pygame.draw.circle(ds, RED, (fx + C // 2, fy + C // 2), C // 2)

    text_sc = font.render("Счёт: " + str(score), True, WHITE)
    text_lv = font.render("Уровень: " + str(level), True, WHITE)
    ds.blit(text_sc, (10, 8))
    ds.blit(text_lv, (450, 8))

    sec=t_left // 1000+1
    f_text=font.render("Еда: "+ str(sec)+ "c", True, (255,165,0))
    ds.blit(f_text,(250,8))

    pygame.display.flip()
    cl.tick(speed)

ds.fill(BLACK)
end = font.render("Игра окончена! Счёт: " + str(score), True, RED)
ds.blit(end, (150, 300))
pygame.display.flip()

waiting = True
while waiting:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            waiting = False
        if event.type == pygame.KEYDOWN:
            waiting = False

pygame.quit()