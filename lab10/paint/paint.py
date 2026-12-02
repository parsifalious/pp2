import pygame
import math

def main():
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    clock = pygame.time.Clock()

    radius = 10
    pencil_radius=5
    mode = "blue"
    tool = "Pencil"
    start_pos = None
    drawing = False

    # Поверхность для хранения рисунков
    canvas = pygame.Surface((640, 480))
    canvas.fill((0, 0, 0))

    while True:

        pressed = pygame.key.get_pressed()

        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]

        for event in pygame.event.get():

            # Выход из программы
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and ctrl_held:
                    return
                if event.key == pygame.K_F4 and alt_held:
                    return
                if event.key == pygame.K_ESCAPE:
                    return

                # Выбор инструмента
                if event.key == pygame.K_1:
                    tool = "Pencil"
                elif event.key == pygame.K_2:
                    tool = "Rectangle"
                elif event.key == pygame.K_3:
                    tool = "Circle"
                elif event.key == pygame.K_4:
                    tool = "Eraser"

                # Изменение размера 
                if event.key == pygame.K_RIGHTBRACKET:
                    radius = min(50, radius + 1)
                elif event.key == pygame.K_LEFTBRACKET:
                    radius = max(5, radius - 1)

                # Выбор цвета
                if event.key == pygame.K_r:
                    mode = "red"
                elif event.key == pygame.K_g:
                    mode = "green"
                elif event.key == pygame.K_b:
                    mode = "blue"
                elif event.key == pygame.K_y:
                    mode = "yellow"
                elif event.key == pygame.K_w:
                    mode = "white"

                # Очистка холста
                if event.key == pygame.K_c:
                    canvas.fill((0, 0, 0))

            # Начало рисования
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    start_pos = event.pos
                    drawing = True

                    if tool == "Pencil":
                        pygame.draw.circle(canvas, mode, start_pos, pencil_radius)

                    elif tool == "Eraser":
                        pygame.draw.circle(canvas, (0, 0, 0), start_pos, radius)

            # Кисть и ластик
            if event.type == pygame.MOUSEMOTION:
                if drawing:
                    if tool == "Pencil":
                        pygame.draw.line(canvas, mode, start_pos, event.pos, pencil_radius )
                        pygame.draw.circle(canvas, mode, event.pos, pencil_radius)
                        start_pos = event.pos

                    elif tool == "Eraser":
                        pygame.draw.line(canvas, (0, 0, 0), start_pos, event.pos, radius * 2)
                        pygame.draw.circle(canvas, (0, 0, 0), event.pos, radius)
                        start_pos = event.pos

            # Завершение рисования фигуры
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 and drawing:

                    end_pos = event.pos

                    # Прямоугольник
                    if tool == "Rectangle":
                        rect = pygame.Rect(
                            min(start_pos[0], end_pos[0]),
                            min(start_pos[1], end_pos[1]),
                            abs(end_pos[0] - start_pos[0]),
                            abs(end_pos[1] - start_pos[1])
                        )

                        pygame.draw.rect(canvas, mode, rect, radius)

                    # Круг
                    elif tool == "Circle":
                        circle_radius = int(math.dist(start_pos, end_pos))

                        pygame.draw.circle(
                            canvas, mode, start_pos, circle_radius, radius
                        )

                    drawing = False

        # Отображение сохранённого рисунка
        screen.blit(canvas, (0, 0))

        # Предпросмотр прямоугольника
        if drawing and tool == "Rectangle":
            end_pos = pygame.mouse.get_pos()

            rect = pygame.Rect(
                min(start_pos[0], end_pos[0]),
                min(start_pos[1], end_pos[1]),
                abs(end_pos[0] - start_pos[0]),
                abs(end_pos[1] - start_pos[1])
            )

            pygame.draw.rect(screen, mode, rect, radius)

        # Предпросмотр круга
        elif drawing and tool == "Circle":
            end_pos = pygame.mouse.get_pos()
            circle_radius = int(math.dist(start_pos, end_pos))

            pygame.draw.circle(
                screen, mode, start_pos, circle_radius, radius
            )

        # Отображение текущего инструмента
        pygame.display.set_caption(
            f"Paint | Tool: {tool} | Size: {radius} | Color: {mode}| Pencil Size: {pencil_radius}"
        )

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
    pygame.quit()