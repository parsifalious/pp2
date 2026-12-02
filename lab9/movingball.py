import pygame
pygame.init()
screen=pygame.display.set_mode((800,600))
x=400
y=300
radius=25
speed=5
clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.quit:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.type=='+':
                radius+=10

    keys=pygame.key.get_pressed()
    if keys[pygame.K_RIGHT] and x+speed<=800-radius:
        x+=speed
    if keys[pygame.K_LEFT] and x-speed>=radius:
        x-=speed
    if keys[pygame.K_UP] and y-speed>=radius:
        y-=speed
    if keys[pygame.K_DOWN] and y+speed<=600-radius:
        y+=speed
    screen.fill((255,255,255))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()