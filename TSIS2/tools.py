import pygame as p
from collections import deque

def fill(s, pos, color):
    old = s.get_at(pos)
    if old == p.Color(*color): return
    q = deque([pos]); s.set_at(pos,color)
    w,h=s.get_size()
    while q:
        x,y=q.popleft()
        for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if 0<=a<w and 0<=b<h and s.get_at((a,b))==old:
                s.set_at((a,b),color); q.append((a,b))

def shape(s,tool,a,b,c,n):
    x,y=a; u,v=b; dx=u-x; dy=v-y
    r=p.Rect(min(x,u),min(y,v),abs(dx),abs(dy))
    if tool=='Line': p.draw.line(s,c,a,b,n)
    elif tool=='Rectangle': p.draw.rect(s,c,r,n)
    elif tool=='Circle': p.draw.circle(s,c,a,int((dx*dx+dy*dy)**.5),n)
    elif tool=='Square':
        d=min(abs(dx),abs(dy)); p.draw.rect(s,c,p.Rect(x-d if dx<0 else x,y-d if dy<0 else y,d,d),n)
    elif tool=='Right triangle': p.draw.polygon(s,c,[a,(x,v),b],n)
    elif tool=='Equilateral':
        d=abs(dx); p.draw.polygon(s,c,[a,(u,y),((x+u)//2,y+int(d*.866)*(1 if dy>=0 else -1))],n)
    elif tool=='Rhombus': p.draw.polygon(s,c,[(r.centerx,r.top),(r.right,r.centery),(r.centerx,r.bottom),(r.left,r.centery)],n)
