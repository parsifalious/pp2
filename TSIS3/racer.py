#Imports
import pygame, sys
from pygame.locals import*
import random, time, json

#Initialzing 
pygame.init()

#Setting up FPS 
FPS=60
FramePerSec=pygame.time.Clock()

#Creating colors
BLUE=(0, 0, 255)
RED=(255, 0, 0)
GREEN=(0, 255, 0)
BLACK=(0, 0, 0)
WHITE=(255, 255, 255)

#Other Variables for use in the program
SCREEN_WIDTH=400
SCREEN_HEIGHT=600
resolution=(400,600)
game_surface=pygame.Surface(resolution)
SPEED=5
SCORE=0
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
REPAIR_PRICE=5
SHIELD_PRICE=1
NITRO_PRICE=1
SHIELD_ACTIVE=False
NITRO_ACTIVE=False
SUPER_ACTIVE=False

#Setting up Fonts
font=pygame.font.SysFont("arialblack", 60)
font_small=pygame.font.SysFont("arialblack", 20)
font_little=pygame.font.SysFont("arialblack", 10)
game_over=font.render("Game Over", True, BLACK)
# текст коинов и счета чтобы юзер видел и различал что за что отвечает
n_coins=font_small.render("Coins:", True,BLACK)
n_score=font_small.render("Score:",True,BLACK)
press_r=font_small.render("Press R to repair for 1 coin",True,BLACK)
nitro_text=font_small.render("Boost for 5 sec",True,BLACK)
super_text=font_small.render("Super for 3 sec",True,BLACK)
shield_text=font_small.render('Shield until hit',True,BLACK)
## # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
background=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/AnimatedStreet.png")
background_backup=background
super_background=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/super_background.png")
super_background=pygame.transform.scale(super_background,(400,600))
nitro=pygame.image.load('/Applications/Стол Рабочий/pp2/TSIS3/boost.png')
nitro=pygame.transform.rotate(nitro,90)
nitro=pygame.transform.scale(nitro,(90,90))

#Create a white screen # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  
DISPLAYSURF=pygame.display.set_mode((400,600))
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
        self.image=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/Enemy.png")
        self.rect=self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40), 0)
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
        if self.rect.top>600:
            SCORE+=1
            self.rect.top=0
            self.rect.midbottom=(random.randint(40,SCREEN_WIDTH-40),0)
            if any(self.rect.colliderect(other.rect) for other in enemies if other is not self):
                self.rect.bottom=-120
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
        self.spawn_time=pygame.time.get_ticks()+random.randint(1000, 15000)
        self.rect.bottom=0
    def move(self):
        if pygame.time.get_ticks()>=self.spawn_time:
            self.rect.move_ip(0,OIL_SPEED)
        if self.rect.top>SCREEN_HEIGHT:
            self.rect.centerx=random.randint(40, SCREEN_WIDTH-40)
            self.rect.bottom=0
            self.spawn_time=pygame.time.get_ticks()+random.randint(1000,max(2000,15000-int(DISTANCE)*10))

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
        if self.rect.top>SCREEN_HEIGHT:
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
        if self.rect.top>SCREEN_HEIGHT:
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
        if self.rect.top>SCREEN_HEIGHT:
            self.kill()




class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/Player.png")
        self.rect=self.image.get_rect()
        self.rect.center=(160, 520)
       
    def move(self):
        pressed_keys=pygame.key.get_pressed()
        if SWAPPED_KEYS:
            if self.rect.left>0:
                if pressed_keys[K_RIGHT]:
                  self.rect.move_ip(-5, 0)
            if self.rect.right<SCREEN_WIDTH:        
                if pressed_keys[K_LEFT]:
                  self.rect.move_ip(5, 0)
        if not SWAPPED_KEYS:
            if self.rect.left>0:
                if pressed_keys[K_LEFT]:
                    self.rect.move_ip(-5, 0)
            if self.rect.right<SCREEN_WIDTH:
                if pressed_keys[K_RIGHT]:
                    self.rect.move_ip(5, 0)
                    


class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.weight=random.randint(1, 3)
        self.image=pygame.image.load("/Applications/Стол Рабочий/pp2/lab10/racer/coin.png") 
        self.image=pygame.transform.scale(self.image, (50, 50))
        self.rect=self.image.get_rect()
        self.rect.center=(random.randint(40,SCREEN_WIDTH-40), 0)    

    def move(self):
        self.rect.move_ip(0,COIN_SPEED)  
        if (self.rect.bottom>600):
            self.rect.center=(random.randint(40, SCREEN_WIDTH-40), 0)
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
enemies=pygame.sprite.Group()
enemies.add(E1)
c_coins=pygame.sprite.Group()
c_coins.add(C1)
oils=pygame.sprite.Group()
oils.add(O1)
all_sprites=pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)
all_sprites.add(O1)
powerups=pygame.sprite.Group()
powerup_spawn_time=pygame.time.get_ticks()+random.randint(5000, 10000)

#  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
# BG MUSIC AND SOUNDS# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
bg_music=pygame.mixer.music.load('/Applications/Стол Рабочий/pp2/TSIS3/bg_music.mp3')
bg_music=pygame.mixer.music.play(-1,0.0)
bg_music_volume=0.2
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
INC_SPEED=pygame.USEREVENT+1
SUPER_TIMER=pygame.USEREVENT+2
NITRO_TIMER=pygame.USEREVENT+3
# изменил интервал смены смены speed на 2 сек
pygame.time.set_timer(INC_SPEED, 2000)
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
# кнопки
play_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/play.png").convert_alpha()
settings_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/settings.png").convert_alpha()
quit_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/quit.png").convert_alpha()
resume_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/resume.png").convert_alpha()
back_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/back.png").convert_alpha()
yes_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/yes.png")
no_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/no.png")
sound_on_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/sound_on.png").convert_alpha()
sound_off_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/sound_off.png").convert_alpha()
red_choice_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/red.png").convert_alpha()
blue_choice_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/blue.png").convert_alpha()
green_choice_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/green.png").convert_alpha()
easy_choice_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/easy.png").convert_alpha()
normal_choice_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/normal.png").convert_alpha()
hard_choice_img=pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/hard.png").convert_alpha()
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 



pop_sound=pygame.mixer.Sound("/Applications/Стол Рабочий/pp2/TSIS3/pop.wav")
class Button():
    def __init__(self,x,y,image,scale):
        width=image.get_width()
        height=image.get_height()
        self.image=pygame.transform.scale(image,(int(width*scale), int(height*scale)))
        self.rect=self.image.get_rect() 
        self.rect.topleft=(x,y)
        self.clicked=False
        self.sound=False


    def draw(self):
        action=False
        pos=pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if not self.sound:
                pop_sound.play()
                self.sound=True
            for event in events:
                if event.type==pygame.MOUSEBUTTONUP and event.button==1 and self.rect.collidepoint(event.pos):
                    action=True
        else:
            self.sound=False
        game_surface.blit(self.image,self.rect)
        return action

logo=pygame.image.load('/Applications/Стол Рабочий/pp2/TSIS3/logo.png').convert_alpha()
logo=pygame.transform.scale(logo,(340, 115))
logo_rect=logo.get_rect(center=(200, 65))

                

play_button=Button(114,125,play_img,0.3)
settings_button=Button(114,280,settings_img,0.3)
quit_button=Button(114,430,quit_img,0.3)
resume_button=Button(114,125,resume_img,0.3)
back_button=Button(30,520,back_img,0.3)
yes_button=Button(0,250,yes_img,0.1)
no_button=Button(170,250,no_img,0.1)
sound_on_button=Button(35,100,sound_on_img,0.15)
sound_off_button=Button(35,100,sound_off_img,0.15)
easy_button=Button(30,360,easy_choice_img,0.15)
normal_button=Button(30,360,normal_choice_img,0.15)
hard_button=Button(30,360,hard_choice_img,0.15)
blue_button=Button(30,250,blue_choice_img,0.15)
red_button=Button(30,250,red_choice_img,0.15)
green_button=Button(30,250,green_choice_img,0.15)




menu_open=pygame.mixer.Sound("/Applications/Стол Рабочий/pp2/TSIS3/menu-open.wav")
quit_text=font_small.render("Are u Sure?", True, BLACK)

sound_enabled=True
sound_rect=pygame.Rect((100,150,200,50))

cars=['Blue','Red',"Green"]
car_images=[P1.image,pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/player_red.png").convert_alpha(),
    pygame.image.load("/Applications/Стол Рабочий/pp2/TSIS3/player_green.png").convert_alpha()]
car_id=0
car_buttons=[blue_button, red_button, green_button]
difficulty=['Easy','Normal','Hard']
difficulty_id=1




# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 

#Game Loop
GAME_OVER=False
GAME_ON=True
game_paused=True
menu_state='main'
previous_state='main'




difficulty_buttons=[easy_button,normal_button,hard_button]
for button in [sound_on_button,sound_off_button]+car_buttons+difficulty_buttons:
    button.image=pygame.transform.scale(button.image,(330,100))
    button.rect=button.image.get_rect(topleft=button.rect.topleft)

DISTANCE=0
FINISH_DISTANCE=1000
countdown=0
finished=False
result_saved=False
player_name=''
BONUS=0
traffic_time=0
road_time=0
nitro_end=0
super_end=0
powerup_end=0
road_event=pygame.Rect(0,-35,80,35)
road_active=False
back_volume=master_volume
sounds.extend([crash_sound,confirm_sound,car_horn,mute_sound,pop_sound,menu_open])

def load_json(filename,default):
    try:
        with open(filename,'r') as file:
            return json.load(file)
    except (OSError,ValueError):
        return default

def save_json(filename,data):
    with open(filename,'w') as file:
        json.dump(data,file,indent=4)

settings=load_json('settings.json',{})
car_id=settings.get('car_id',0)%3
difficulty_id=settings.get('difficulty_id',1)%3
mute=settings.get('mute',False)
back_volume=settings.get('volume',1.0)
master_volume=0 if mute else back_volume
car_images=[pygame.transform.scale(image,P1.rect.size) for image in car_images]
P1.image=car_images[car_id]
leaderboard=load_json('leaderboard.json',[])

def update_volume():
    pygame.mixer.music.set_volume(bg_music_volume*master_volume)
    for sound in sounds:
        sound.set_volume(sfx_volume*master_volume)

def save_settings():
    save_json('settings.json',{'car_id':car_id,'difficulty_id':difficulty_id,'mute':mute,'volume':back_volume if mute else master_volume})

def toggle_sound():
    global mute,master_volume,back_volume
    mute=not mute
    if mute:
        back_volume=master_volume
        master_volume=0
    else:
        master_volume=back_volume
    update_volume()
    save_settings()

def text_button(text,x,y,width=180,height=55):
    image=pygame.Surface((width,height),pygame.SRCALPHA)
    pygame.draw.rect(image,(45,48,53),image.get_rect(),border_radius=10)
    pygame.draw.rect(image,(210,210,210),image.get_rect(),3,border_radius=10)
    label=font_small.render(text,True,WHITE)
    image.blit(label,label.get_rect(center=(width//2,height//2)))
    return Button(x,y,image,1)

leaderboard_button=text_button('Leaderboard',110,225)
retry_button=text_button('Retry',110,410)
main_button=text_button('Main Menu',110,480)

def total_score():
    return SCORE+COINS*10+int(DISTANCE)+BONUS

def reset_game():
    global SCORE,COINS,SPEED,OIL_SPEED,COIN_SPEED,DISTANCE,GAME_OVER,game_paused,menu_state
    global SWAPPED_KEYS,SWAPPED_END,NITRO_ACTIVE,SHIELD_ACTIVE,SUPER_ACTIVE,background,powerup_spawn_time,countdown,finished,result_saved
    global BONUS,traffic_time,road_time,road_active
    SCORE=COINS=DISTANCE=BONUS=0
    enemies.empty()
    road_active=False
    traffic_time=pygame.time.get_ticks()+6000
    road_time=pygame.time.get_ticks()+8000
    SPEED=[3,5,8][difficulty_id]
    OIL_SPEED=3
    COIN_SPEED=5
    SWAPPED_KEYS=NITRO_ACTIVE=SHIELD_ACTIVE=SUPER_ACTIVE=False
    SWAPPED_END=0
    background=background_backup
    powerups.empty()
    all_sprites.empty()
    all_sprites.add(P1,E1,C1,O1)
    enemies.add(E1)
    oils.add(O1)
    P1.rect.center=(160,520)
    E1.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
    E1.drift=False
    E1.drift_end=0
    E1.direction=0
    C1.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
    C1.weight=random.randint(1,3)
    O1.rect.bottom=0
    O1.spawn_time=pygame.time.get_ticks()+5000
    powerup_spawn_time=pygame.time.get_ticks()+7000
    for timer in [SUPER_TIMER,NITRO_TIMER]:
        pygame.time.set_timer(timer,0)
        pygame.event.clear(timer)
    pygame.time.set_timer(INC_SPEED,2000)
    boost_sound.stop()
    GAME_OVER=finished=result_saved=False
    game_paused=False
    menu_state='game'
    countdown=pygame.time.get_ticks()+3000

update_volume()

while GAME_ON:
    events=pygame.event.get()
    if game_paused and not GAME_OVER:
        game_surface.blit(background_backup,(0,0))
        if menu_state=='main':
            game_surface.blit(logo,logo_rect)
            if play_button.draw():
                menu_state='username'
                player_name=''
                confirm_sound.play()
            if leaderboard_button.draw():
                menu_state='leaderboard'
            if settings_button.draw():
                previous_state=menu_state
                menu_state='settings'
                confirm_sound.play()
            if quit_button.draw():
                previous_state=menu_state
                menu_state='quit'
        elif menu_state=='game':
            if resume_button.draw():
                game_paused=False
                confirm_sound.play()
            if settings_button.draw():
                previous_state=menu_state
                menu_state='settings'
                confirm_sound.play()
            if quit_button.draw():
                previous_state=menu_state
                menu_state='quit'

        elif menu_state=='settings':
            settings_title=font.render("Settings", True, BLACK)
            settings_rect=settings_title.get_rect(center=(200, 60))
            game_surface.blit(settings_title, settings_rect)
            if mute:
                clicked=sound_off_button.draw()
            else:
                clicked=sound_on_button.draw()
            if clicked:
                toggle_sound()
            if car_buttons[car_id].draw():
                car_id=(car_id+1)%len(cars)
                P1.image=car_images[car_id]
                save_settings()
            if difficulty_buttons[difficulty_id].draw():
                old_speed=[3,5,8][difficulty_id]
                difficulty_id=(difficulty_id+1)%len(difficulty)
                SPEED+=[3,5,8][difficulty_id]-old_speed
                save_settings()

            if back_button.draw():
                menu_state=previous_state
                confirm_sound.play()

        elif menu_state=='username':
            for i,line in enumerate(['Enter your name',player_name or '_','Press ENTER to start']):
                label=font_small.render(line,True,BLACK)
                game_surface.blit(label,label.get_rect(center=(200,180+i*55)))
            if back_button.draw():
                menu_state='main'
        elif menu_state=='leaderboard':
            title=font_small.render('TOP 10',True,BLACK)
            game_surface.blit(title,title.get_rect(center=(200,50)))
            for i,row in enumerate(leaderboard[:10]):
                label=font_small.render(f"{i+1}. {row['name']} | {row['score']} | {row.get('distance',0)}m",True,BLACK)
                game_surface.blit(label,(10,100+i*36))
            if back_button.draw():
                menu_state='main'
        elif menu_state=='quit':
            quit_text=font.render("Are u Sure?", True, BLACK)
            game_surface.blit(quit_text, (10,125))
            if yes_button.draw():
                GAME_ON=False
            if no_button.draw():
                menu_state=previous_state








    #Cycles through all events occuring  
    for event in events:
        #изменил изменение спида на 0.25
        if event.type==INC_SPEED and not GAME_OVER and not game_paused and pygame.time.get_ticks()>=countdown:
            SPEED+=[0.08,0.15,0.25][difficulty_id]      
        if event.type==QUIT:
            pygame.quit()
            sys.exit()
        if event.type==pygame.KEYDOWN:
            if menu_state=='username':
                if event.key==pygame.K_RETURN and player_name.strip():
                    reset_game()
                elif event.key==pygame.K_ESCAPE:
                    menu_state='main'
                elif event.key==pygame.K_BACKSPACE:
                    player_name=player_name[:-1]
                elif event.unicode.isprintable() and len(player_name)<12:
                    player_name+=event.unicode
                continue
            #при проигрыше у юзера есть выбор либо квитнуть либо рестартнуть игру
            if GAME_OVER and result_saved:
                if event.key==pygame.K_r:
                    reset_game()
                elif event.key==pygame.K_ESCAPE:
                    GAME_OVER=False
                    game_paused=True
                    menu_state='main'
                elif event.key==pygame.K_q:
                    GAME_ON=False

            if event.key==pygame.K_ESCAPE and not GAME_OVER:
                if menu_state=='game':
                    menu_open.play()
                    game_paused=not game_paused
                elif menu_state in ('settings','quit'):
                    menu_state=previous_state

                    

            if event.key in (pygame.K_PLUS,pygame.K_EQUALS) and not mute:
                master_volume=min(1.0,master_volume+0.10)
                update_volume()
                save_settings()
            if event.key==pygame.K_MINUS and not mute:
                master_volume=max(0.0,master_volume-0.10)
                update_volume()
                save_settings()
            if event.key==pygame.K_m:
                toggle_sound()

            if event.key==pygame.K_r and not GAME_OVER and not game_paused and SWAPPED_KEYS:
                if COINS>=REPAIR_PRICE:
                    repair_sound.play()
                    COINS-=REPAIR_PRICE
                    SWAPPED_KEYS=False

        if event.type==SUPER_TIMER and not GAME_OVER and SUPER_ACTIVE:
            SUPER_ACTIVE=False
            super_sound.play()
            background=background_backup
            all_sprites.add(E1)
            enemies.add(E1)
            all_sprites.add(O1)
            oils.add(O1)
            O1.rect.bottom=0
            O1.spawn_time=pygame.time.get_ticks()+random.randint(1000, 10000)
            E1.rect.center=(random.randint(40, SCREEN_WIDTH-40), 0)
        if event.type==NITRO_TIMER and not GAME_OVER and NITRO_ACTIVE:
            NITRO_ACTIVE=False
            SPEED-=NITRO_SPEED
            OIL_SPEED-=NITRO_SPEED
            COIN_SPEED-=NITRO_SPEED


    if not GAME_OVER and not game_paused and pygame.time.get_ticks()<countdown:
        game_surface.blit(background,(0,0))
        game_surface.blit(P1.image,P1.rect)
        number=(countdown-pygame.time.get_ticks()+999)//1000
        label=font.render(str(number),True,WHITE)
        game_surface.blit(label,label.get_rect(center=(200,300)))
    elif not GAME_OVER and not game_paused:
        now=pygame.time.get_ticks()
        DISTANCE=min(FINISH_DISTANCE,DISTANCE+SPEED/60)
        if not SUPER_ACTIVE and now>=traffic_time:
            if len(enemies)<min(4,1+int(DISTANCE)//250):
                enemy=Enemy()
                enemy.rect.midbottom=(random.choice([90,200,310]),0)
                if not pygame.sprite.spritecollideany(enemy,enemies):
                    enemies.add(enemy)
                    all_sprites.add(enemy)
            traffic_time=now+max(1800,6000-int(DISTANCE)*4)
        if not road_active and not SUPER_ACTIVE and now>=road_time:
            road_event.midbottom=(random.choice([90,200,310]),0)
            road_active=True
        if road_active:
            road_event.y+=int(SPEED)
            if road_event.top>SCREEN_HEIGHT or road_event.colliderect(P1.rect):
                if road_event.colliderect(P1.rect):
                    if not NITRO_ACTIVE and not SHIELD_ACTIVE and not SUPER_ACTIVE:
                        NITRO_ACTIVE=True
                        SPEED+=NITRO_SPEED
                        OIL_SPEED+=NITRO_SPEED
                        COIN_SPEED+=NITRO_SPEED
                        nitro_end=now+3000
                        pygame.time.set_timer(NITRO_TIMER,3000,loops=1)
                        BONUS+=25
                road_active=False
                road_time=now+random.randint(6000,12000)
        if DISTANCE>=FINISH_DISTANCE:
            finished=True
            GAME_OVER=True

        game_surface.blit(background, (0,0))
        scores=font_small.render(str(total_score()), True, BLACK)
        game_surface.blit(scores, (75,10))
        game_surface.blit(n_score, (10,10))
        money=font_small.render(str(COINS),True, BLACK)
        game_surface.blit(n_coins,(285,10))
        game_surface.blit(money,(350,10))
        distance_text=font_small.render(f"Distance: {int(DISTANCE)}/{FINISH_DISTANCE}",True,BLACK)
        remaining_text=font_small.render(f"Remaining: {max(0,FINISH_DISTANCE-int(DISTANCE))}",True,BLACK)
        game_surface.blit(remaining_text,(10,65))
        game_surface.blit(distance_text,(10,40))
        if road_active:
            pygame.draw.rect(game_surface,(0,180,255),road_event)
            game_surface.blit(font_little.render("BOOST",True,WHITE),road_event.topleft)

        


        if not powerups and not SUPER_ACTIVE and not NITRO_ACTIVE and not SHIELD_ACTIVE and pygame.time.get_ticks()>=powerup_spawn_time:
            powerup=random.choice([N1,SH1,SU1])
            powerup.rect.centerx=random.randint(40,SCREEN_WIDTH-40)
            powerup.rect.bottom=0
            powerup_end=now+7000
            powerups.add(powerup)
            all_sprites.add(powerup)
            powerup_spawn_time=pygame.time.get_ticks()+random.randint(5000, 15000)
        if now>=powerup_end:
            for powerup in powerups:
                powerup.kill()
        if SUPER_ACTIVE:
            game_surface.blit(font_small.render(f"Super: {max(0,(super_end-now+999)//1000)}s",True,BLACK),(125,140))

        if SWAPPED_KEYS:
            game_surface.blit(press_r,(70,140))

        if SWAPPED_KEYS and pygame.time.get_ticks()>=SWAPPED_END:
            SWAPPED_KEYS=False
        for entity in all_sprites:
            entity.move()
            game_surface.blit(entity.image, entity.rect)

        if NITRO_ACTIVE and not SHIELD_ACTIVE and not SUPER_ACTIVE:
            game_surface.blit(font_small.render(f"Nitro: {max(0,(nitro_end-now+999)//1000)}s",True,BLACK),(130,140))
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
                    enemy.rect.midbottom=(random.randint(40,SCREEN_WIDTH-40),0)
                    break

        if not SHIELD_ACTIVE and not finished and pygame.sprite.spritecollideany(P1, enemies):
            GAME_OVER=True
            crash_sound.play()
            boost_sound.stop()
        elif pygame.sprite.spritecollideany(P1, c_coins):
            coin_sound.play()
            COINS+=C1.weight
            C1.weight=random.randint(1,3)
            C1.rect.center=(random.randint(40, SCREEN_WIDTH-40), 0)
        if pygame.sprite.spritecollideany(C1, enemies):
            C1.rect.center=(random.randint(40,SCREEN_WIDTH-40), 0) 

        for enemy in enemies:
            if O1.rect.bottom>0 and pygame.sprite.spritecollideany(enemy,oils):
                oil_sound.play()
                enemy.drift=True
                enemy.drift_end=pygame.time.get_ticks()+3000
                enemy.direction=random.choice([-1, 1])
                O1.rect.bottom=0
                O1.spawn_time=pygame.time.get_ticks()+random.randint(1000,max(2000,15000-int(DISTANCE)*10))

            
        if pygame.sprite.spritecollideany(P1,oils):
            oil_sound.play()
            O1.rect.center=(random.randint(40,SCREEN_WIDTH-40),0)
            O1.spawn_time=pygame.time.get_ticks()+random.randint(1000,max(2000,15000-int(DISTANCE)*10))
            O1.rect.bottom=0
            SWAPPED_KEYS=True
            SWAPPED_END=pygame.time.get_ticks()+5000
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
        if SU1 in powerups and pygame.sprite.collide_rect(P1,SU1) and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
            SUPER_ACTIVE=True
            super_end=now+3000
            BONUS+=50
            background=super_background
            for entity in all_sprites:
                if entity not in(P1,C1):
                    entity.kill()
            super_sound.play()
            pygame.time.set_timer(SUPER_TIMER,3000,loops=1)
            SU1.kill()
        
        if SH1 in powerups and pygame.sprite.collide_rect(P1,SH1) and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
            shield_sound.play()
            SHIELD_ACTIVE=True
            BONUS+=25
            SH1.kill()

        if N1 in powerups and pygame.sprite.collide_rect(P1,N1) and not NITRO_ACTIVE and not SUPER_ACTIVE and not SHIELD_ACTIVE:
            boost_sound.play()
            nitro_end=now+5000
            BONUS+=25
            NITRO_ACTIVE=True
            SPEED+=NITRO_SPEED
            OIL_SPEED+=NITRO_SPEED
            COIN_SPEED+=NITRO_SPEED
            pygame.time.set_timer(NITRO_TIMER,5000,loops=1)
            N1.kill()
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
        
        for powerup in powerups:
            if pygame.sprite.spritecollideany(powerup,enemies):
                powerup.kill()

        








    elif GAME_OVER:
        if not result_saved:
            leaderboard.append({'name':player_name,'score':total_score(),'distance':int(DISTANCE),'coins':COINS})
            leaderboard.sort(key=lambda row:row['score'],reverse=True)
            leaderboard=leaderboard[:10]
            save_json('leaderboard.json',leaderboard)
            result_saved=True
            boost_sound.stop()
        game_surface.fill((45,48,53))
        title=font.render('Finish!' if finished else 'Game Over',True,WHITE)
        game_surface.blit(title,title.get_rect(center=(200,100)))
        for i,text in enumerate([f'Score: {total_score()}',f'Distance: {int(DISTANCE)}',f'Coins: {COINS}']):
            label=font_small.render(text,True,WHITE)
            game_surface.blit(label,label.get_rect(center=(200,200+i*55)))
        if retry_button.draw():
            reset_game()
        if main_button.draw():
            GAME_OVER=False
            game_paused=True
            menu_state='main'

    if NITRO_ACTIVE and not GAME_OVER and not game_paused:
        xoff=random.randint(-shake_intensity, shake_intensity)
        yoff=random.randint(-shake_intensity, shake_intensity)
    else:
        xoff, yoff=0, 0

    DISPLAYSURF.fill((255,0,0))
    DISPLAYSURF.blit(game_surface,(xoff,yoff))
    pygame.display.update()
    FramePerSec.tick(FPS)
