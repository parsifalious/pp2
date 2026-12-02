import pygame
# импортим рандом
import random

from pygame.locals import *

pygame.init()

screen = pygame.display.set_mode((600,400))


running = True

x = 50
y = 50

fruit_color = (200,120,0)

snake_color = (50,200,50)


segments = [[50,50],[60,50],[70,50],[80,50]]

dir = "r"


image_lib = {}

def load_image(path):
    loaded_image = image_lib.get(path)
    if loaded_image == None:
        loaded_image = pygame.image.load(path)
        image_lib[path] = loaded_image
    return loaded_image

pygame.mixer.music.load("/Applications/Стол Рабочий/pp2/lab10/snake/open-source-lab-dreamy-times-358804.mp3")
pygame.mixer.music.play()

sfx_lib = {}

def load_sfx(path):
    sfx = sfx_lib.get(path)
    if sfx == None:
        sfx = pygame.mixer.Sound(path)
        sfx_lib[path] = sfx
    return sfx
# стена
wall = load_image("/Applications/Стол Рабочий/pp2/lab10/snake/wall.jpeg")
wall=pygame.transform.scale(wall,(20,20))

walls=[
    pygame.Rect(0, 0, 20, 400),    
    pygame.Rect(580, 0, 20, 400),  
    pygame.Rect(0, 0, 600, 20),  
    pygame.Rect(0, 380, 600, 20)
]
def generate_food():
    while True:
        x=random.randrange(20,580,10)
        y=random.randrange(20,380,10)
        if [x,y] not in segments:
            return[x,y]
fruit=generate_food()
SCORE,LEVEL,SPEED=0,1,3
clock=pygame.time.Clock()
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            snake_color = (255,0,0)
            load_sfx("/Applications/Стол Рабочий/pp2/lab10/snake/gc.wav").play()

    klava = pygame.key.get_pressed()

    if klava[K_UP] and dir != "d":
        dir = "u"
    elif klava[K_DOWN] and dir != "u":
        dir = "d"
    elif klava[K_LEFT] and dir != "r":
        dir = "l"
    elif klava[K_RIGHT] and dir != "l":
        dir = "r"

    tail=segments[0].copy()
    x = segments[-1][0]
    y = segments[-1][1]

    if dir == "r":
        segments[-1][0]+=10
    if dir == "l":
        segments[-1][0]-=10
    if dir == "u":
        segments[-1][1]-=10
    if dir == "d":
        segments[-1][1]+=10
    # голова
    head_rect = pygame.Rect(segments[-1][0], segments[-1][1], 9, 9)
    for wall_rect in walls:
        if head_rect.colliderect(wall_rect):
            running = False
    # граница
    if segments[-1][0] < 0 or segments[-1][0] >= 600 or segments[-1][1] < 0 or segments[-1][1] >= 400:
        running = False
    

    for i in range(0,len(segments)-1):
        segments[i][0] = segments[i+1][0]
        segments[i][1] = segments[i+1][1]

    segments[len(segments)-2][0] = x
    segments[len(segments)-2][1] = y
    # проверка на столкновение с собственным телом 
    if segments[-1] in segments[:-1]:
        running = False
    #   проверка сьели ли фрукт
    if segments[-1]==fruit:
        SCORE+=1
        segments.insert(0,tail)
        fruit=generate_food()
        if SCORE%3==0:
            LEVEL+=1
            SPEED+=1
    
    screen.fill((255,255,255))
    # отрисовка стен по краям
    for x in range(0, 600, 20):
        screen.blit(wall, (x, 0))
        screen.blit(wall, (x, 380))

    for y in range(0, 400, 20):
        screen.blit(wall, (0, y))
        screen.blit(wall, (580, y))

    for segment in segments:
        pygame.draw.rect(screen,snake_color,pygame.Rect(segment[0],segment[1],9,9))

    pygame.draw.rect(screen,fruit_color,pygame.Rect(fruit[0],fruit[1],9,9))

    font = pygame.font.SysFont("times new roman",20)
    # текст счета и уровня
    score_text = font.render("Score: " + str(SCORE), True, (0,0,0))
    level_text = font.render("Level: " + str(LEVEL), True, (0,0,0))
    screen.blit(score_text, (30, 25))
    screen.blit(level_text, (480, 25))
    
    # скорость игры не статичная 
    clock.tick(SPEED)
    pygame.display.flip()
