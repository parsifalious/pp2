import pygame
pygame.init()
pygame.mixer.init()
screen=pygame.display.set_mode((400,400))
index=0
songs=["/Applications/Стол Рабочий/pp2/lab9/music_player/music/Вова Солодков - Барабулька.mp3",
       "/Applications/Стол Рабочий/pp2/lab9/music_player/music/Gazan - 67 (Six Seven).mp3"]
pygame.mixer.music.load(songs[index])
pygame.mixer.music.play()
clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_p:
                pygame.mixer.music.play()
            if event.key==pygame.K_s:
                pygame.mixer.music.stop()
            if event.key==pygame.K_RIGHT:
                index=(index+1)%len(songs)
                pygame.mixer.music.load(songs[index])
                pygame.mixer.music.play()

            if event.key==pygame.K_LEFT:
                index=(index-1)%len(songs)
                pygame.mixer.music.load(songs[index])
                pygame.mixer.music.play()
    screen.fill((0,0,0))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
        