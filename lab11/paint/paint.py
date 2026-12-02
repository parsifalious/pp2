import pygame
import math


# Draw geometric shapes
def draw_shape(surface, tool, mode, start_pos, end_pos, radius):
    x1, y1 = start_pos
    x2, y2 = end_pos

    width = abs(x2 - x1)
    height = abs(y2 - y1)

    x = min(x1, x2)
    y = min(y1, y2)

    # Rectangle
    if tool == "Rectangle":
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(surface, mode, rect, radius)

    # Circle
    elif tool == "Circle":
        circle_radius = int(math.dist(start_pos, end_pos))
        pygame.draw.circle(surface, mode, start_pos, circle_radius, radius)

    # Square
    elif tool == "Square":
        side = min(width, height)

        sx = x1 if x2 >= x1 else x1 - side
        sy = y1 if y2 >= y1 else y1 - side

        rect = pygame.Rect(sx, sy, side, side)
        pygame.draw.rect(surface, mode, rect, radius)

    # Right triangle
    elif tool == "Right Triangle":
        points = [
            (x1, y1),
            (x1, y2),
            (x2, y2)
        ]
        pygame.draw.polygon(surface, mode, points, radius)

    # Equilateral triangle
    elif tool == "Equilateral Triangle":
        side = width
        h = side * math.sqrt(3) / 2

        points = [
            (x + side / 2, y),
            (x, y + h),
            (x + side, y + h)
        ]
        pygame.draw.polygon(surface, mode, points, radius)

    # Rhombus
    elif tool == "Rhombus":
        points = [
            (x + width / 2, y),
            (x + width, y + height / 2),
            (x + width / 2, y + height),
            (x, y + height / 2)
        ]
        pygame.draw.polygon(surface, mode, points, radius)


def main():
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    clock = pygame.time.Clock()

    radius = 10
    pencil_radius = 5
    mode = "blue"
    tool = "Pencil"
    start_pos = None
    drawing = False

    # Surface for storing drawings
    canvas = pygame.Surface((640, 480))
    canvas.fill((0, 0, 0))

    while True:

        pressed = pygame.key.get_pressed()

        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]

        for event in pygame.event.get():

            # Exit the program
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_w and ctrl_held:
                    return

                if event.key == pygame.K_F4 and alt_held:
                    return

                if event.key == pygame.K_ESCAPE:
                    return

                # Select drawing tool
                if event.key == pygame.K_1:
                    tool = "Pencil"

                elif event.key == pygame.K_2:
                    tool = "Rectangle"

                elif event.key == pygame.K_3:
                    tool = "Circle"

                elif event.key == pygame.K_4:
                    tool = "Eraser"

                elif event.key == pygame.K_5:
                    tool = "Square"

                elif event.key == pygame.K_6:
                    tool = "Right Triangle"

                elif event.key == pygame.K_7:
                    tool = "Equilateral Triangle"

                elif event.key == pygame.K_8:
                    tool = "Rhombus"

                # Change brush size
                if event.key == pygame.K_RIGHTBRACKET:
                    radius = min(50, radius + 1)

                elif event.key == pygame.K_LEFTBRACKET:
                    radius = max(5, radius - 1)

                # Select color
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

                # Clear canvas
                if event.key == pygame.K_c:
                    canvas.fill((0, 0, 0))

            # Start drawing
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    start_pos = event.pos
                    drawing = True

                    if tool == "Pencil":
                        pygame.draw.circle(
                            canvas, mode, start_pos, pencil_radius
                        )

                    elif tool == "Eraser":
                        pygame.draw.circle(
                            canvas, (0, 0, 0), start_pos, radius
                        )

            # Pencil and eraser movement
            if event.type == pygame.MOUSEMOTION:
                if drawing:

                    if tool == "Pencil":
                        pygame.draw.line(
                            canvas, mode, start_pos,
                            event.pos, pencil_radius
                        )

                        pygame.draw.circle(
                            canvas, mode, event.pos, pencil_radius
                        )

                        start_pos = event.pos

                    elif tool == "Eraser":
                        pygame.draw.line(
                            canvas, (0, 0, 0), start_pos,
                            event.pos, radius * 2
                        )

                        pygame.draw.circle(
                            canvas, (0, 0, 0), event.pos, radius
                        )

                        start_pos = event.pos

            # Finish drawing a shape
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 and drawing:

                    end_pos = event.pos

                    if tool not in ("Pencil", "Eraser"):
                        draw_shape(
                            canvas, tool, mode,
                            start_pos, end_pos, radius
                        )

                    drawing = False

        # Display saved drawings
        screen.blit(canvas, (0, 0))

        # Live preview of geometric shapes
        if drawing and tool not in ("Pencil", "Eraser"):
            end_pos = pygame.mouse.get_pos()

            draw_shape(
                screen, tool, mode,
                start_pos, end_pos, radius
            )

        # Display current tool, size and color
        pygame.display.set_caption(
            f"Paint | Tool: {tool} | Size: {radius} | Color: {mode}"
        )

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
    pygame.quit()