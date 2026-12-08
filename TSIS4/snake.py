import pygame
import random
import json
from pathlib import Path
from pygame.locals import *
import db

pygame.init()
screen=pygame.display.set_mode((600,400))
pygame.display.set_caption('Snake TSIS 4')
clock=pygame.time.Clock()
font=pygame.font.SysFont('arial',20)
small=pygame.font.SysFont('arial',15)
big=pygame.font.SysFont('arial',36)
base=Path(__file__).parent
settings_path=base/'settings.json'
settings={'color':[50,200,50],'grid':False,'sound':True}
try:
    settings.update(json.loads(settings_path.read_text()))
except (OSError,ValueError):
    pass
colors=[[50,200,50],[50,120,255],[255,180,30],[200,70,200],[240,70,70]]
wall=None
sound=None
old=base.parent/'lab10'/'snake'
for folder in [base/'assets',old]:
    if (folder/'wall.jpeg').exists():
        wall=pygame.transform.scale(pygame.image.load(str(folder/'wall.jpeg')),(20,20))
    if pygame.mixer.get_init():
        if (folder/'gc.wav').exists():
            sound=pygame.mixer.Sound(str(folder/'gc.wav'))
        music=folder/'open-source-lab-dreamy-times-358804.mp3'
        if music.exists():
            pygame.mixer.music.load(str(music))
            pygame.mixer.music.play(-1)

def apply_sound():
    if pygame.mixer.get_init():
        pygame.mixer.music.set_volume(0.4 if settings['sound'] else 0)

def save_settings():
    settings_path.write_text(json.dumps(settings,indent=4))
    apply_sound()

def beep():
    if sound and settings['sound']:
        sound.play()

apply_sound()
error=''
try:
    db.init_db()
except Exception as e:
    error='Database unavailable: check config.py'

cells=[[x,y] for x in range(20,580,10) for y in range(20,380,10)]
segments=[]
obstacles=[]
fruit=poison=powerup=None
username=''
state='main'
running=True
rows=[]
buttons={}

def text(value,x,y,f=font,color=(235,240,235)):
    screen.blit(f.render(str(value),True,color),(x,y))

def button(name,x,y,w=220,h=35):
    rect=pygame.Rect(x,y,w,h)
    buttons[name]=rect
    color=(52,110,80) if rect.collidepoint(pygame.mouse.get_pos()) else (38,65,55)
    pygame.draw.rect(screen,color,rect,border_radius=7)
    label=font.render(name,True,(255,255,255))
    screen.blit(label,label.get_rect(center=rect.center))

def generate_food():
    free=[p for p in cells if p not in segments and p not in obstacles and p not in (fruit,poison,powerup)]
    return random.choice(free) if free else None

def generate_obstacles():
    # Keep the entire outer ring and regular corridors open.
    # Isolated blocks cannot form a closed enclosure.
    candidates=[p for p in cells if p[0]%30==0 and p[1]%30==0 and p not in segments and p not in (fruit,poison,powerup) and all(abs(p[0]-s[0])+abs(p[1]-s[1])>30 for s in segments)]
    return random.sample(candidates,min(len(candidates),(LEVEL-2)*4,40))

def start_game():
    global segments,dir,SCORE,LEVEL,SPEED,fruit,fruit_weight,fruit_time,poison,powerup,power_kind,power_time,active,active_end,obstacles,best,state,next_power,next_poison,last_move,error
    try:
        db.init_db()
        best=db.personal_best(username)
        error=''
    except Exception:
        error='Database unavailable: check config.py'
        return
    segments=[[50,50],[60,50],[70,50],[80,50]]
    dir='r'
    SCORE,LEVEL,SPEED=0,1,3
    obstacles=[]
    fruit=poison=powerup=None
    fruit=generate_food()
    fruit_weight=random.randint(1,3)
    fruit_time=pygame.time.get_ticks()
    next_poison=fruit_time+4000
    next_power=fruit_time+6000
    power_kind=''
    power_time=0
    active=''
    active_end=0
    last_move=fruit_time
    state='game'

def finish():
    global state,best,error
    state='over'
    best=max(best,SCORE)
    try:
        db.save_result(username,SCORE,LEVEL)
        error=''
    except Exception:
        error='Result not saved: database unavailable'

def show_leaderboard():
    global rows,state,error
    try:
        rows=db.leaderboard()
        error=''
    except Exception:
        rows=[]
        error='Database unavailable'
    state='leaderboard'

while running:
    now=pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type==QUIT:
            running=False
        if event.type==KEYDOWN:
            if state=='main':
                if event.key==K_BACKSPACE:
                    username=username[:-1]
                elif event.key==K_RETURN and username.strip():
                    username=username.strip()
                    start_game()
                elif event.unicode.isprintable() and len(username)<50:
                    username+=event.unicode
            elif state=='game':
                if event.key==K_ESCAPE:
                    finish()
        if event.type==MOUSEBUTTONUP and event.button==1:
            clicked=next((name for name,rect in buttons.items() if rect.collidepoint(event.pos)),None)
            if clicked=='Play' and username.strip():
                username=username.strip()
                start_game()
            elif clicked=='Retry':
                start_game()
            elif clicked=='Leaderboard':
                show_leaderboard()
            elif clicked=='Settings':
                state='settings'
            elif clicked in ('Back','Main Menu','Save & Back'):
                save_settings()
                state='main'
            elif clicked=='Quit':
                running=False
            elif clicked=='Grid':
                settings['grid']=not settings['grid']
                save_settings()
            elif clicked=='Sound':
                settings['sound']=not settings['sound']
                save_settings()
            elif clicked=='Color':
                index=colors.index(settings['color']) if settings['color'] in colors else -1
                settings['color']=colors[(index+1)%len(colors)]
                save_settings()
            buttons={}

    if state=='game':
        if active in ('Speed boost','Slow motion') and now>=active_end:
            active=''
        if now-fruit_time>=5000:
            fruit=generate_food()
            fruit_weight=random.randint(1,3)
            fruit_time=now
        if poison is None and now>=next_poison:
            poison=generate_food()
        if powerup is None and not active and now>=next_power:
            powerup=generate_food()
            power_kind=random.choice(['Speed boost','Slow motion','Shield'])
            power_time=now
        if powerup is not None and now-power_time>=8000:
            powerup=None
            next_power=now+4000
        speed=SPEED
        if active=='Speed boost':
            speed+=4
        elif active=='Slow motion':
            speed=max(1,SPEED-2)
        if now-last_move>=1000/speed:
            last_move=now
            klava=pygame.key.get_pressed()
            if klava[K_UP] and dir!='d': dir='u'
            elif klava[K_DOWN] and dir!='u': dir='d'
            elif klava[K_LEFT] and dir!='r': dir='l'
            elif klava[K_RIGHT] and dir!='l': dir='r'
            x,y=segments[-1]
            dx,dy={'r':(10,0),'l':(-10,0),'u':(0,-10),'d':(0,10)}[dir]
            head=[x+dx,y+dy]
            if head not in cells or head in obstacles or head in segments[1:]:
                if active=='Shield':
                    active=''
                    next_power=now+4000
                    # Skip the collision and turn toward a free neighboring cell.
                    for direction,(a,b) in [('r',(10,0)),('l',(-10,0)),('u',(0,-10)),('d',(0,10))]:
                        candidate=[x+a,y+b]
                        if candidate in cells and candidate not in obstacles and candidate not in segments[1:]:
                            dir=direction
                            head=candidate
                            break
                    else:
                        head=None
                else:
                    finish()
                    head=None
            if state=='game' and head is not None:
                tail=segments.pop(0)
                segments.append(head)
                if head==fruit:
                    old_SCORE=SCORE
                    SCORE+=fruit_weight
                    segments.insert(0,tail)
                    fruit=None
                    fruit=generate_food()
                    fruit_weight=random.randint(1,3)
                    fruit_time=now
                    beep()
                    if SCORE//3>old_SCORE//3:
                        LEVEL+=1
                        SPEED+=1
                        if LEVEL>=3:
                            obstacles=generate_obstacles()
                if head==poison:
                    segments=segments[2:]
                    poison=None
                    next_poison=now+random.randint(3000,7000)
                    if len(segments)<=1:
                        finish()
                if state=='game' and head==powerup:
                    active=power_kind
                    active_end=now+5000
                    powerup=None
                    next_power=now+4000
                    beep()

    screen.fill((19,28,25))
    buttons={}
    if state=='main':
        text('SNAKE',235,25,big)
        text('Enter username:',190,85)
        pygame.draw.rect(screen,(55,70,65),(150,110,300,32),border_radius=5)
        text(username[-27:]+'|',160,115)
        button('Play',190,155)
        button('Leaderboard',190,200)
        button('Settings',190,245)
        button('Quit',190,290)
    elif state=='settings':
        text('Settings',230,25,big)
        button('Color',100,100,180)
        pygame.draw.rect(screen,settings['color'],(310,100,80,35))
        button('Grid',100,155,180)
        text('ON' if settings['grid'] else 'OFF',310,160)
        button('Sound',100,210,180)
        text('ON' if settings['sound'] else 'OFF',310,215)
        button('Save & Back',190,320)
    elif state=='leaderboard':
        text('Top 10',240,10,big)
        for label,x in [('Rank',20),('Username',80),('Score',270),('Level',350),('Date',420)]:
            text(label,x,60,small)
        for i,(name,score,level,date) in enumerate(rows):
            y=85+i*23
            for value,x in [(i+1,20),(name[:20],80),(score,270),(level,350),(date.strftime('%Y-%m-%d'),420)]:
                text(value,x,y,small)
        button('Back',190,340)
    elif state=='over':
        text('Game Over',210,40,big)
        text('Score: '+str(SCORE),220,110)
        text('Level: '+str(LEVEL),220,145)
        text('Personal best: '+str(best),220,180)
        button('Retry',190,240)
        button('Main Menu',190,290)
    elif state=='game':
        if settings['grid']:
            for x in range(20,580,10): pygame.draw.line(screen,(32,45,40),(x,20),(x,380))
            for y in range(20,380,10): pygame.draw.line(screen,(32,45,40),(20,y),(580,y))
        for x in range(0,600,20):
            for y in (0,380):
                if wall: screen.blit(wall,(x,y))
                else: pygame.draw.rect(screen,(95,100,95),(x,y,20,20))
        for y in range(20,380,20):
            for x in (0,580):
                if wall: screen.blit(wall,(x,y))
                else: pygame.draw.rect(screen,(95,100,95),(x,y,20,20))
        for p in obstacles: pygame.draw.rect(screen,(130,130,130),(*p,10,10))
        for p in segments: pygame.draw.rect(screen,settings['color'],(*p,9,9))
        if fruit: pygame.draw.rect(screen,[(255,0,0),(255,165,0),(128,0,128)][fruit_weight-1],(*fruit,9,9))
        if poison: pygame.draw.rect(screen,(125,0,20),(*poison,9,9))
        if powerup: pygame.draw.rect(screen,{'Speed boost':(255,230,0),'Slow motion':(0,200,255),'Shield':(255,255,255)}[power_kind],(*powerup,9,9))
        text(f'Score: {SCORE}    Level: {LEVEL}    Best: {best}',25,0,small)
        if active:
            remaining='until hit' if active=='Shield' else str(max(0,(active_end-now+999)//1000))+'s'
            text(active+' '+remaining,25,381,small)
        elif powerup:
            text(power_kind+' on field',25,381,small)
    if error and state!='game':
        text(error,20,380,small,(255,130,130))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
