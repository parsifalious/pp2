import pygame
import datetime
pygame.init()
screen=pygame.display.set_mode((800,600))
mickey=pygame.image.load("/Applications/Стол Рабочий/pp2/lab9/mickeys_clock/images/clock_face.jpg")
mickey=pygame.transform.scale(mickey,(800,600))
minute_hand=pygame.image.load("/Applications/Стол Рабочий/pp2/lab9/mickeys_clock/images/minute.png")
second_hand=pygame.image.load("/Applications/Стол Рабочий/pp2/lab9/mickeys_clock/images/second.png")
clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.quit:
            running=False
    now=datetime.datetime.now()
    minute=now.minute
    second=now.second
    minute_angle=-minute*6
    second_angle=-second*6
    minute_rotate=pygame.transform.rotate(minute_hand,minute_angle)
    second_rotate=pygame.transform.rotate(second_hand,second_angle)
    minute_rect=minute_rotate.get_rect(center=(400,300))
    second_rect=second_rotate.get_rect(center=(400,300))
    screen.fill((255,255,255))
    screen.blit(mickey,(0,0))
    screen.blit(minute_rotate,minute_rect)
    screen.blit(second_rotate,second_rect)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()