import pygame
from pathlib import Path


def run():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((640, 300))
    pygame.display.set_caption('Music Player')
    font = pygame.font.Font(None, 30)
    clock = pygame.time.Clock()
    tracks = sorted(f for f in (Path(__file__).parent / 'music').rglob('*') if f.suffix.lower() in ('.wav', '.mp3'))
    index = 0
    playing = False
    duration = 0
    def play():
        nonlocal playing, duration
        if tracks:
            pygame.mixer.music.load(str(tracks[index]))
            duration = pygame.mixer.Sound(str(tracks[index])).get_length()
            pygame.mixer.music.play()
            playing = True
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                elif event.key == pygame.K_p:
                    play()
                elif event.key == pygame.K_s:
                    pygame.mixer.music.stop()
                    playing = False
                elif tracks and event.key in (pygame.K_n, pygame.K_b):
                    # Wrap around at either end of the playlist.
                    index = (index + (1 if event.key == pygame.K_n else -1)) % len(tracks)
                    play()
        if playing and not pygame.mixer.music.get_busy():
            playing = False
        pos = max(0, pygame.mixer.music.get_pos()/1000) if playing else 0
        screen.fill((25, 30, 42))
        lines = [tracks[index].name if tracks else 'No tracks found', 'Playing' if playing else 'Stopped', f'{pos:.1f} / {duration:.1f} seconds', 'P Play | S Stop | N Next | B Back | Q Quit']
        for i, line in enumerate(lines):
            screen.blit(font.render(line, True, (240, 240, 240)), (25, 25+i*48))
        pygame.draw.rect(screen, (75, 75, 75), (25, 240, 590, 12))
        pygame.draw.rect(screen, (80, 200, 120), (25, 240, int(590*min(1,pos/duration)) if duration else 0, 12))
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
