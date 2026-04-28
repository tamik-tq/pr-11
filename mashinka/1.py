import pygame
import random
import os
pygame.init()

ds=pygame.display.set_mode((600,600))
cl=pygame.time.Clock()
font=pygame.font.SysFont("Arial",20)

base_dir = os.path.dirname(os.path.abspath(__file__))

px=275
py=520
ps=7

ex=random.randint(25,575)
ey=0
es=3

bx=random.randint(25,575)
by=0
bs=3

score=0
lives=3

car=pygame.image.load(os.path.join(base_dir, "image", "mashinka.png")).convert_alpha()
car=pygame.transform.scale(car,(60,100))

mash=pygame.image.load(os.path.join(base_dir,"image", "redm.png")).convert_alpha()
mash=pygame.transform.scale(mash,(60,100))

road=pygame.image.load(os.path.join(base_dir, "image", "daroga.jpg")).convert()
road=pygame.transform.scale(road,(600,600))
road=pygame.transform.rotate(road, 90)

coin=pygame.image.load(os.path.join(base_dir, "image", "moneta.png")).convert_alpha()
coin=pygame.transform.scale(coin,(40,40))


run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and px>30:
        px-=ps
    if keys[pygame.K_RIGHT] and px<520:
        px+=ps

    by+=bs
    ey+=es

    player=pygame.Rect(px,py,40,100)
    ball=pygame.Rect(bx, by, 40, 40)
    enemy=pygame.Rect(ex,ey,40,100)

    if player.colliderect(ball):
        pp=random.randint(1,3)
        score+=pp
        bx=random.randint(50,535)
        by=0
        es+=1
        ps+=1
    
    if player.colliderect(enemy):
        lives-=1

    if by>600:
        bx=random.randint(25,575)
        by=0

    if ey>600:
        ex=random.randint(25,575)
        ey=0

    if lives<=0:
        run=False

    ds.blit(road,(0,0))
    ds.blit(car,(px,py))
    ds.blit(coin,(bx,by))
    ds.blit(mash,(ex,ey))

    text_sc=font.render("очко: " +str(score), True,(255,255,255))
    text_lv=font.render("жизнь: " + str(lives), True,(255,255,255))
    ds.blit(text_sc,(10,10))
    ds.blit(text_lv,(500,10))

    pygame.display.flip()
    cl.tick(60)

ds.fill((0,0,0))
text_end=font.render("игра окончена! счет: " +str(score),True,(255,255,255))
ds.blit(text_end,(250,250))
pygame.display.flip()
wat=True
while wat:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            wat=False
        if event.type==pygame.K_ESCAPE:
            wat=False

pygame.quit()