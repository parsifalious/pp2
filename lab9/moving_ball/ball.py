import pygame


def run():
    pygame.init()
    width, height = 640, 480
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Moving Ball')
    clock = pygame.time.Clock()
    x, y, radius = width // 2, height // 2, 25
    moves = {pygame.K_UP: (0, -20), pygame.K_DOWN: (0, 20),
             pygame.K_LEFT: (-20, 0), pygame.K_RIGHT: (20, 0)}
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key in moves:
                dx, dy = moves[event.key]
                nx, ny = x + dx, y + dy
                # Accept movement only when the whole ball stays inside.
                if radius <= nx <= width-radius and radius <= ny <= height-radius:
                    x, y = nx, ny
        screen.fill((255, 255, 255))
        pygame.draw.circle(screen, (255, 0, 0), (x, y), radius)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()
