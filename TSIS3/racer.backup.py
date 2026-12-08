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
resolution=(400,600)
game_surface=pygame.Surface(resolution)
SPEED = 5
SCORE = 0
OIL_SPEED=3
SWAPPED_KEYS=False
SWAPPED_END=0
NITRO_SPEED=5
# screenshake
xoff,yoff=0,0 
shake_intensity=3
# pricelist 
COINS=0
COIN_SPEED=5
SUPER_PRICE=1
REPAIR_PRICE=1
SHIELD_PRICE=1
NITRO_PRICE=1
SHIELD_ACTIVE=False
NITRO_ACTIVE=False
SUPER_ACTIVE=False

#Setting up Fonts
font = pygame.font.SysFont("Verdana", 60)
font_small = pygame.font.SysFont("Verdana", 20)
game_over = font.render("Game Over", True, BLACK)
# текст коинов и счета чтобы юзер видел и различал что за что отвечает
n_coins=font_small.render("Coins:", True,BLACK)
n_score=font_small.render("Score:",True,BLACK)
press_r=font_small.render("Press R to repair for 5 coins",True,BLACK)
nitro_text=font_small.render("Boost for 5 sec",True,BLACK)
super_text=font_small.render("Super for 3 sec",True,BLACK)
shield_text=font_small.render('Shield until hit',True,BLACK)
## # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
background = pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/AnimatedStreet.png")
background_backup=background
super_background=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/super_background.png")
super_background=pygame.transform.scale(super_background,(400,600))
nitro=pygame.image.load('/Applications/Стол Рабочий/pp2/TSIS3/boost.png')
nitro=pygame.transform.rotate(nitro,90)
nitro=pygame.transform.scale(nitro,(90,90))

#Create a white screen # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  
DISPLAYSURF = pygame.display.set_mode((400,600))
DISPLAYSURF.fill(WHITE)
pygame.display.set_caption("Racer Game")
# shield # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
shield=pygame.image.load('/Applications/Стол Рабочий/pp2/TSIS3/shield.png')
shield=pygame.transform.scale(shield,(150,150))
shield.set_alpha(100)
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 


class Enemy(pygame.sprite.Sprite):
      def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/Enemy.png")
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40,SCREEN_WIDTH-40), 0)
        self.drift=False
        self.drift_end=0
        self.direction=0

      def move(self):
        global SCORE
        self.rect.move_ip(0,SPEED)
        if self.drift:
            self.rect.move_ip(self.direction*2,0)
            if self.rect.left<0:
                self.rect.left=0
            if self.rect.right>SCREEN_WIDTH:
                self.rect.right=SCREEN_WIDTH    
        if self.drift and pygame.time.get_ticks()>=self.drift_end:
            self.drift=False
        if (self.rect.bottom > 600):
            SCORE += 1
            self.rect.top = 0
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)
            self.drift=False
            self.drift_end=0
            self.direction=0

class Oil(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/oil.png")
        self.image=pygame.transform.scale(self.image,(60,60))
        self.rect=self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
        self.spawn_time=pygame.time.get_ticks() + random.randint(1000, 15000)
        self.rect.bottom=0
    def move(self):
        if pygame.time.get_ticks()>=self.spawn_time:
            self.rect.move_ip(0,OIL_SPEED)
        if self.rect.top>SCREEN_HEIGHT:
            self.rect.centerx = random.randint(40, SCREEN_WIDTH - 40)
            self.rect.bottom = 0
            self.spawn_time = pygame.time.get_ticks() + random.randint(1000, 15000)

class Super(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/super_icon.png")
        self.image=pygame.transform.scale(self.image,(80,80))
        self.rect=self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
        self.rect.bottom=0
    def move(self):
        self.rect.move_ip(0, 5)
        if self.rect.top >SCREEN_HEIGHT:
            self.kill()


class Shield(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load('/Applications/Стол Рабочий/pp2/TSIS3/shield_icon.png')
        self.image=pygame.transform.scale(self.image,(80,80))
        self.rect=self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
        self.rect.bottom=0
    def move(self):
        self.rect.move_ip(0, 5)
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

class Nitro(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load('/Applications/Стол Рабочий/pp2/TSIS3/nitro_icon.png')
        self.image=pygame.transform.scale(self.image,(80,80))
        self.image=pygame.transform.rotate(self.image,90)
        self.rect=self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
        self.rect.bottom=0
    def move(self):
        self.rect.move_ip(0, 5)
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()




class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/Player.png")
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
       
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if SWAPPED_KEYS:
            if self.rect.left > 0:
                if pressed_keys[K_RIGHT]:
                  self.rect.move_ip(-5, 0)
            if self.rect.right < SCREEN_WIDTH:        
                if pressed_keys[K_LEFT]:
                  self.rect.move_ip(5, 0)
        if not SWAPPED_KEYS:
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


#Setting up Sprites # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #        
P1=Player()
E1=Enemy()
C1=Coin()
O1=Oil()
SU1=Super()
SH1=Shield()
N1=Nitro()

#Creating Sprites Groups # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
enemies = pygame.sprite.Group()
enemies.add(E1)
c_coins=pygame.sprite.Group()
c_coins.add(C1)
oils=pygame.sprite.Group()
oils.add(O1)
all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)
all_sprites.add(O1)
powerups = pygame.sprite.Group()
powerup_spawn_time=pygame.time.get_ticks() + random.randint(5000, 10000)

#  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
# BG MUSIC AND SOUNDS# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
bg_music=pygame.mixer.music.load('/Applications/Стол Рабочий/pp2/TSIS3/bg_music.mp3')
bg_music=pygame.mixer.music.play(-1,0.0)
bg_music_volume=0.5
bg_music=pygame.mixer.music.set_volume(bg_music_volume)
crash_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/crash.wav')
super_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/super.mp3')
coin_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/lab10/racer/coin_sound.mp3')
oil_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/oil_sound.mp3')
repair_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/repair.mp3')
shield_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/shield_sound.mp3')
boom_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/boom.mp3')
boost_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/boost_sound.wav')
boom_sound.set_volume(1)
confirm_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/confirm.wav')
car_horn=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/car-horn.wav')
tick_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/tick.wav')
tick_sound.set_volume(0.3)
sfx_volume=0.8
master_volume=1.0
mute=False
mute_sound=pygame.mixer.Sound('/Applications/Стол Рабочий/pp2/TSIS3/mute.mp3')
mute_sound.set_volume(0.25)
sounds=[super_sound,coin_sound,oil_sound,repair_sound,shield_sound,boom_sound,tick_sound,boost_sound]
for sound in sounds:
    sound.set_volume(sfx_volume)
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 


#Adding a new User event 
INC_SPEED = pygame.USEREVENT + 1
SUPER_TIMER=pygame.USEREVENT+2
NITRO_TIMER=pygame.USEREVENT+3
# изменил интервал смены смены speed на 2 сек
pygame.time.set_timer(INC_SPEED, 2000)
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
start_option=font.render("Game Over", True, BLACK)
#Game Loop
GAME_OVER=False
MENU=True
GAME_ON=True





# while MENU:
    # GAME_ON=False
    # game_surface.fill(WHITE)
    # game_surface.blit(start_option,(130,140))
    # DISPLAYSURF.blit(game_surface,(0,0))
    # pygame.display.update()
    # FramePerSec.tick(FPS)
while GAME_ON:

    #Cycles through all events occuring  
    for event in pygame.event.get():
        #изменил изменение спида на 0.25
        if event.type == INC_SPEED and not GAME_OVER:
            SPEED += 0.15      
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            #при проигрыше у юзера есть выбор либо квитнуть либо рестартнуть игру
            if event.key == pygame.K_r and GAME_OVER:
                confirm_sound.play()
                SCORE,COINS,SPEED,OIL_SPEED,COIN_SPEED=0,0,5,3,5
                P1.rect.center = (160, 520)
                E1.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)
                C1.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)
                C1.weight = random.randint(1, 3)
                GAME_OVER = False
                pygame.time.set_timer(INC_SPEED, 5000)
                SWAPPED_KEYS = False
                SWAPPED_END = 0
                NITRO_ACTIVE=False
                SHIELD_ACTIVE=False
                SUPER_ACTIVE=False
                pygame.time.set_timer(NITRO_TIMER, 0)
                pygame.time.set_timer(SUPER_TIMER, 0)
                pygame.event.clear(NITRO_TIMER)
                pygame.event.clear(SUPER_TIMER)
                master_volume=back_volume
                pygame.mixer.music.set_volume(bg_music_volume*master_volume)
                for sound in sounds:
                    sound.set_volume(sfx_volume*master_volume)
                for enemy in enemies:
                    enemy.drift = False
                    enemy.drift_end = 0
                    enemy.direction = 0
            if event.key == pygame.K_q and GAME_OVER:
                confirm_sound.play()
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_f and not GAME_OVER:
                # при активации супера уменьшается количество супера и меняется фон 
                if COINS>=SUPER_PRICE and not SHIELD_ACTIVE and not NITRO_ACTIVE and not SUPER_ACTIVE:
                    COINS-=SUPER_PRICE
                    SUPER_ACTIVE=True
                    background=super_background
                    for entity in all_sprites:
                        if entity not in(P1,C1):
                            entity.kill()
                    super_sound.play()
                    pygame.time.set_timer(SUPER_TIMER, 3000, loops=1)
            if event.key in (pygame.K_PLUS,pygame.K_EQUALS):
                tick_sound.play()
                master_volume=min(1.0,master_volume+0.10)
                pygame.mixer.music.set_volume(bg_music_volume*master_volume)
                for sound in sounds:
                    sound.set_volume(sfx_volume*master_volume)
                
            if event.key==pygame.K_MINUS:
                tick_sound.play()
                master_volume=max(0.0,master_volume-0.10)
                pygame.mixer.music.set_volume(bg_music_volume*master_volume)
                for sound in sounds:
                    sound.set_volume(sfx_volume*master_volume)

            if event.key==pygame.K_SPACE and not GAME_OVER:
                if COINS>=NITRO_PRICE and not SUPER_ACTIVE and not SHIELD_ACTIVE and not NITRO_ACTIVE:
                    COINS-=NITRO_PRICE
                    boost_sound.play()
                    NITRO_ACTIVE=True
                    SPEED+=NITRO_SPEED
                    OIL_SPEED+=NITRO_SPEED
                    COIN_SPEED+=NITRO_SPEED
                    pygame.time.set_timer(NITRO_TIMER,5000,loops=1)



            if event.key==pygame.K_m:
                mute=not mute
                if mute:
                    mute_sound.play()
                    back_volume=master_volume
                    master_volume=0
                    pygame.mixer.music.set_volume(bg_music_volume*master_volume)
                    for sound in sounds:
                        sound.set_volume(sfx_volume*master_volume)
                else:
                    mute_sound.play()
                    master_volume=back_volume
                    pygame.mixer.music.set_volume(bg_music_volume*master_volume)
                    for sound in sounds:
                        sound.set_volume(sfx_volume*master_volume)
            

            if event.key==pygame.K_s and not GAME_OVER:
                if COINS>=SHIELD_PRICE and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
                    COINS-=SHIELD_PRICE
                    shield_sound.play()
                    SHIELD_ACTIVE=True
            if event.key==pygame.K_r and not GAME_OVER and SWAPPED_KEYS:
                if COINS>=REPAIR_PRICE:
                    repair_sound.play()
                    COINS-=REPAIR_PRICE
                    SWAPPED_KEYS=False

        if event.type==SUPER_TIMER:
            SUPER_ACTIVE=False
            super_sound.play()
            background=background_backup
            all_sprites.add(E1)
            enemies.add(E1)
            all_sprites.add(O1)
            oils.add(O1)
            O1.rect.bottom = 0
            O1.spawn_time = pygame.time.get_ticks() + random.randint(1000, 10000)
            E1.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)
        if event.type==NITRO_TIMER:
            NITRO_ACTIVE=False
            SPEED-=NITRO_SPEED
            OIL_SPEED-=NITRO_SPEED
            COIN_SPEED-=NITRO_SPEED


    if not GAME_OVER:

        game_surface.blit(background, (0,0))
        scores = font_small.render(str(SCORE), True, BLACK)
        game_surface.blit(scores, (75,10))
        game_surface.blit(n_score, (10,10))
        money=font_small.render(str(COINS),True, BLACK)
        game_surface.blit(n_coins,(285,10))
        game_surface.blit(money,(350,10))

        


        if not powerups and not SUPER_ACTIVE and not NITRO_ACTIVE and not SHIELD_ACTIVE and pygame.time.get_ticks()>=powerup_spawn_time:
            powerup=random.choice([N1,SH1,SU1])
            powerup.rect.centerx=random.randint(40,SCREEN_WIDTH-40)
            powerup.rect.bottom=0
            powerups.add(powerup)
            all_sprites.add(powerup)
            powerup_spawn_time = pygame.time.get_ticks() + random.randint(5000, 15000)
        if SUPER_ACTIVE and not SHIELD_ACTIVE and not NITRO_ACTIVE:
            game_surface.blit(super_text,(125,140))

        if SWAPPED_KEYS:
            game_surface.blit(press_r,(70,140))

        if SWAPPED_KEYS and pygame.time.get_ticks() >= SWAPPED_END:
            SWAPPED_KEYS=False
        for entity in all_sprites:
            entity.move()
            game_surface.blit(entity.image, entity.rect)

        if NITRO_ACTIVE and not SHIELD_ACTIVE and not SUPER_ACTIVE:
            game_surface.blit(nitro_text,(130,140))
            nitro_rect=nitro.get_rect(center=P1.rect.midbottom)
            game_surface.blit(nitro,nitro_rect)

        if SHIELD_ACTIVE and not NITRO_ACTIVE and not SUPER_ACTIVE:
            shield_rect=shield.get_rect(center=P1.rect.center)
            game_surface.blit(shield,shield_rect)
            game_surface.blit(shield_text,(135,140))

        if SHIELD_ACTIVE and pygame.sprite.spritecollideany(P1, enemies):
            for enemy in enemies:
                if pygame.sprite.collide_rect(P1,enemy):
                    SHIELD_ACTIVE=False
                    boom_sound.play()
                    E1.rect.center = (random.randint(40,SCREEN_WIDTH-40), 0)

        if not SHIELD_ACTIVE and pygame.sprite.spritecollideany(P1, enemies):
            GAME_OVER=True
            crash_sound.play()
            boost_sound.stop()
            back_volume=master_volume
            master_volume=0
            pygame.mixer.music.set_volume(bg_music_volume*master_volume)
            for sound in sounds:
                sound.set_volume(sfx_volume*master_volume)

        elif pygame.sprite.spritecollideany(P1, c_coins):
            coin_sound.play()
            COINS+=C1.weight
            C1.weight=random.randint(1,3)
            C1.rect.center=(random.randint(40, SCREEN_WIDTH - 40), 0)
        if pygame.sprite.spritecollideany(C1, enemies):
            C1.rect.center=(random.randint(40,SCREEN_WIDTH-40), 0) 

        for enemy in enemies:
            if O1.rect.bottom>0 and pygame.sprite.spritecollideany(enemy,oils):
                oil_sound.play()
                enemy.drift=True
                enemy.drift_end = pygame.time.get_ticks() + 3000
                enemy.direction = random.choice([-1, 1])
                O1.rect.bottom = 0
                O1.spawn_time = pygame.time.get_ticks() + random.randint(1000, 15000)

            
        if pygame.sprite.spritecollideany(P1,oils):
            oil_sound.play()
            O1.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
            O1.spawn_time=pygame.time.get_ticks() + random.randint(1000, 15000)
            O1.rect.bottom=0
            SWAPPED_KEYS=True
            SWAPPED_END=pygame.time.get_ticks()+5000

        if SU1 in powerups and pygame.sprite.collide_rect(P1,SU1) and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
            SUPER_ACTIVE=True
            background=super_background
            for entity in all_sprites:
                if entity not in(P1,C1):
                    entity.kill()
                    super_sound.play()
                    pygame.time.set_timer(SUPER_TIMER, 3000, loops=1)
            SU1.kill()
        
        if SH1 in powerups and pygame.sprite.collide_rect(P1,SH1) and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
            shield_sound.play()
            SHIELD_ACTIVE=True
            SH1.kill()

        if N1 in powerups and pygame.sprite.collide_rect(P1,N1) and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
            boost_sound.play()
            NITRO_ACTIVE=True
            SPEED+=NITRO_SPEED
            OIL_SPEED+=NITRO_SPEED
            COIN_SPEED+=NITRO_SPEED
            pygame.time.set_timer(NITRO_TIMER,5000,loops=1)
            N1.kill()

        

        








    else:
        game_surface.fill(RED)
        game_surface.blit(game_over, (30, 250))

        restart=font_small.render("Press R to restart", True, BLACK)
        exit=font_small.render("Press Q to exit", True, BLACK)
        power=font_small.render("Press S to use superpowers",True,BLACK)
        hint_1=font_small.render("Hint: for each 15 coins you can use",True,BLACK)
        hint_2=font_small.render("superpowers",True,BLACK)
        game_surface.blit(restart, (100, 350))
        game_surface.blit(exit, (110, 380))
        game_surface.blit(power,(20,410))
        game_surface.blit(hint_1,(20,440))
        game_surface.blit(hint_2,(130,470))

    if NITRO_ACTIVE and not GAME_OVER:
        xoff = random.randint(-shake_intensity, shake_intensity)
        yoff = random.randint(-shake_intensity, shake_intensity)
    else:
        xoff, yoff = 0, 0

    DISPLAYSURF.fill((255,0,0))
    DISPLAYSURF.blit(game_surface,(xoff,yoff))
    pygame.display.update()
    FramePerSec.tick(FPS)
