import pygame
from datetime import datetime
from pathlib import Path


def run():
    pygame.init()
    screen = pygame.display.set_mode((840, 630))
    pygame.display.set_caption("Mickey's Clock")
    folder = Path(__file__).parent / 'images'
    face = pygame.transform.smoothscale(pygame.image.load(str(folder / 'clock_face.jpg')).convert(), (840, 630))
    hands = [pygame.transform.smoothscale(pygame.image.load(str(folder / name)).convert_alpha(), (456, 456)) for name in ('minute.png', 'second.png')]
    center = (419, 316)
    fps = pygame.time.Clock()
    font = pygame.font.Font(None, 30)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        now = datetime.now()
        screen.blit(face, (0, 0))
        # Each minute or second corresponds to six clockwise degrees.
        for hand, value in zip(hands, (now.minute, now.second)):
            rotated = pygame.transform.rotate(hand, -6 * value)
            screen.blit(rotated, rotated.get_rect(center=center))
        pygame.draw.circle(screen, (35, 35, 35), center, 7)
        label = font.render(now.strftime('%M:%S'), True, (30, 30, 30))
        screen.blit(label, label.get_rect(center=(420, 603)))
        pygame.display.flip()
        fps.tick(30)
    pygame.quit()
