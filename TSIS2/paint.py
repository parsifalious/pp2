import pygame as p
from datetime import datetime
from pathlib import Path
from tools import fill, shape
p.init()
W,H,T=1100,750,120
screen=p.display.set_mode((W,H)); p.display.set_caption('TSIS 2 Paint')
canvas=p.Surface((W,H-T)); canvas.fill('white')
font=p.font.SysFont('Arial',18); textfont=p.font.SysFont('Arial',28)
clock=p.time.Clock()
tools=['Pencil','Line','Rectangle','Circle','Square','Right triangle','Equilateral','Rhombus','Eraser','Fill','Text']
colors=[(0,0,0),(255,255,255),(220,30,30),(30,100,220),(30,170,70),(240,190,20),(150,50,180),(255,130,20)]
tool='Pencil'; color=colors[0]; size=5; start=last=None; textpos=None; typed=''; running=True; status='Ctrl+S: save | 1/2/3: brush size'
buttons=[(p.Rect(i%6*180+5,i//6*30+5,175,27),t) for i,t in enumerate(tools)]
palette=[(p.Rect(5+i*36,70,30,30),c) for i,c in enumerate(colors)]
def local(pos): return (pos[0],pos[1]-T)
def commit_text():
    if typed: canvas.blit(textfont.render(typed,True,color),textpos)
while running:
    for e in p.event.get():
        if e.type==p.QUIT: running=False
        elif e.type==p.KEYDOWN:
            if e.key==p.K_s and e.mod&p.KMOD_CTRL:
                name=Path(__file__).parent / ('canvas_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.png'); p.image.save(canvas,str(name)); status='Saved: '+name.name
            elif textpos is not None:
                if e.key==p.K_RETURN: commit_text(); textpos=None; typed=''
                elif e.key==p.K_ESCAPE: textpos=None; typed=''
                elif e.key==p.K_BACKSPACE: typed=typed[:-1]
                elif e.unicode.isprintable(): typed+=e.unicode
            elif e.key in (p.K_1,p.K_2,p.K_3): size={p.K_1:2,p.K_2:5,p.K_3:10}[e.key]
        elif e.type==p.MOUSEBUTTONDOWN and e.button==1:
            if e.pos[1]<T:
                for r,t in buttons:
                    if r.collidepoint(e.pos): tool=t; textpos=None; typed=''
                for r,c in palette:
                    if r.collidepoint(e.pos): color=c
            else:
                pos=local(e.pos)
                if tool=='Fill': fill(canvas,pos,color)
                elif tool=='Text': textpos=pos; typed=''
                else:
                    start=last=pos
                    if tool in ('Pencil','Eraser'): p.draw.circle(canvas,(255,255,255) if tool=='Eraser' else color,pos,max(1,size//2))
        elif e.type==p.MOUSEMOTION and start is not None and tool in ('Pencil','Eraser'):
            pos=local(e.pos); p.draw.line(canvas,(255,255,255) if tool=='Eraser' else color,last,pos,size); last=pos
        elif e.type==p.MOUSEBUTTONUP and e.button==1 and start is not None:
            if tool not in ('Pencil','Eraser'): shape(canvas,tool,start,local(e.pos),color,size)
            start=last=None
    preview=canvas.copy()
    if start is not None and tool not in ('Pencil','Eraser'): shape(preview,tool,start,local(p.mouse.get_pos()),color,size)
    if textpos is not None:
        img=textfont.render(typed,True,color); preview.blit(img,textpos); x,y=textpos; p.draw.line(preview,color,(x+img.get_width(),y),(x+img.get_width(),y+28),2)
    screen.fill((225,228,233)); screen.blit(preview,(0,T))
    for r,t in buttons:
        p.draw.rect(screen,(150,190,240) if t==tool else (245,245,245),r,border_radius=4); screen.blit(font.render(t,True,'black'),(r.x+6,r.y+3))
    for r,c in palette:
        p.draw.rect(screen,c,r); p.draw.rect(screen,(80,80,80),r,3 if c==color else 1)
    screen.blit(font.render(f'Brush: {size}px | {status}',True,'black'),(310,76)); p.display.flip(); clock.tick(60)
p.quit()
