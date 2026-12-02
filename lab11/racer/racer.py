#Imports
import pygame, sys
from pygame.locals import *
import random, time

#Initialzing 
pygame.init()

#Setting up FPS 
FPS = 60
FramePerSec = pygame.time.Clock()

#Creating colors
BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

#Other Variables for use in the program
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
SCORE = 0
# КОИНЫ
COINS=0
COIN_SPEED=5
SUPER=1

#Setting up Fonts
font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 20)
game_over = font.render("Game Over", True, BLACK)
# текст коинов и счета чтобы юзер видел и различал что за что отвечает
n_coins=font_small.render("Coins:", True,BLACK)
n_score=font_small.render("Score:",True,BLACK)
n_super=font_small.render("Super:",True,BLACK)

background = pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/AnimatedStreet.png")
background_backup=background
super_background=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/super_background.png")
super_background=pygame.transform.scale(super_background,(400,600))

#Create a white screen 
DISPLAYSURF = pygame.display.set_mode((400,600))
DISPLAYSURF.fill(WHITE)
pygame.display.set_caption("Racer Game")


class Enemy(pygame.sprite.Sprite):
      def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/Enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40,SCREEN_WIDTH-40), 0)

      def move(self):
        global SCORE
        self.rect.move_ip(0,SPEED)
        if (self.rect.bottom > 600):
            SCORE += 1
            self.rect.top = 0
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/Player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
       
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        
        if self.rect.left > 0:
              if pressed_keys[K_LEFT]:
                  self.rect.move_ip(-5, 0)
        if self.rect.right < SCREEN_WIDTH:        
              if pressed_keys[K_RIGHT]:
                  self.rect.move_ip(5, 0)


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.weight = random.randint(1, 3)
        self.image=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/coin.png") 
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect=self.image.get_rect()
        self.rect.center = (random.randint(40,SCREEN_WIDTH-40), 0)    

    def move(self):
        self.rect.move_ip(0,COIN_SPEED)  
        if (self.rect.bottom>600):
            self.rect.center=(random.randint(40, SCREEN_WIDTH - 40), 0)
            self.weight=random.randint(1,3)

#Setting up Sprites        
P1 = Player()
E1 = Enemy()
C1=Coin()

#Creating Sprites Groups
enemies = pygame.sprite.Group()
enemies.add(E1)
c_coins=pygame.sprite.Group()
c_coins.add(C1)
all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)

#Adding a new User event 
INC_SPEED = pygame.USEREVENT + 1
SUPER_TIMER=pygame.USEREVENT+2
# изменил интервал смены смены speed на 2 сек
pygame.time.set_timer(INC_SPEED, 2000)

#Game Loop
GAME_OVER=False

while True:
      
    #Cycles through all events occuring  
    for event in pygame.event.get():
        #изменил изменение спида на 0.25
        if event.type == INC_SPEED and not GAME_OVER:
              SPEED += 0.25      
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            #при проигрыше у юзера есть выбор либо квитнуть либо рестартнуть игру
            if event.key == pygame.K_r and GAME_OVER:
                SCORE,COINS,SPEED,SUPER=0,0,5,1
                P1.rect.center = (160, 520)
                E1.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)
                C1.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)
                C1.weight = random.randint(1, 3)
                GAME_OVER = False
                pygame.time.set_timer(INC_SPEED, 2000)
            if event.key == pygame.K_q and GAME_OVER:
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_SPACE and SUPER>0:
                # при активации супера уменьшается количество супера и меняется фон 
                SUPER-=1
                background=super_background
                for entity in all_sprites:
                    if entity not in(P1,C1):
                        entity.kill()
                pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/super.mp3').play()
                pygame.time.set_timer(SUPER_TIMER, 3000, loops=1)
        if event.type==SUPER_TIMER:
            pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/super.mp3').play()
            background=background_backup
            all_sprites.add(E1)
            enemies.add(E1)
            E1.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)


    if not GAME_OVER:

        DISPLAYSURF.blit(background, (0,0))
        scores = font_small.render(str(SCORE), True, BLACK)
        DISPLAYSURF.blit(scores, (75,10))
        DISPLAYSURF.blit(n_score, (10,10))
        money=font_small.render(str(COINS),True, BLACK)
        DISPLAYSURF.blit(n_coins,(285,10))
        DISPLAYSURF.blit(money,(350,10))
        superpower=font_small.render(str(SUPER),True,BLACK)
        DISPLAYSURF.blit(n_super,(155,10))
        DISPLAYSURF.blit(superpower,(225,10))

        
        #Moves and Re-draws all Sprites
        for entity in all_sprites:
            entity.move()
            DISPLAYSURF.blit(entity.image, entity.rect)
        if pygame.sprite.spritecollideany(P1, enemies):
            GAME_OVER=True
            pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/crash.wav').play()
        elif pygame.sprite.spritecollideany(P1, c_coins):
            pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/coin_sound.mp3').play()
            old_COINS=COINS
            COINS+=C1.weight
            C1.weight=random.randint(1,3)
            if COINS//15>old_COINS//15:
                SUPER+=1
                SPEED+=1
            C1.rect.center=(random.randint(40, SCREEN_WIDTH - 40), 0)
        if pygame.sprite.spritecollideany(C1, enemies):
            C1.rect.center=(random.randint(40,SCREEN_WIDTH-40), 0)  
    
    else:
        DISPLAYSURF.fill(RED)
        DISPLAYSURF.blit(game_over, (30, 250))

        restart=font_small.render("Press R to restart", True, BLACK)
        exit=font_small.render("Press Q to exit", True, BLACK)
        power=font_small.render("Press spacebar to use superpowers",True,BLACK)
        hint_1=font_small.render("Hint: for each 15 coins you can use",True,BLACK)
        hint_2=font_small.render("superpowers",True,BLACK)
        DISPLAYSURF.blit(restart, (100, 350))
        DISPLAYSURF.blit(exit, (110, 380))
        DISPLAYSURF.blit(power,(20,410))
        DISPLAYSURF.blit(hint_1,(20,440))
        DISPLAYSURF.blit(hint_2,(130,470))


    pygame.display.update()
    FramePerSec.tick(FPS)
