import pygame

pygame.init()

WIDTH, HEIGHT = 900, 700
ds = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Краска")
cl = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 18)

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)

COLORS = [
    (0, 0, 0),       # чёрный
    (255, 0, 0),     # красный
    (0, 255, 0),     # зелёный
    (0, 0, 255),     # синий
    (255, 255, 0),   # жёлтый
    (255, 165, 0),   # оранжевый
    (128, 0, 128),   # фиолетовый
    (0, 255, 255),   # голубой
    (255, 255, 255), # белый
]

TOOLS = ["Карандаш", "Прямоугольник", "Круг", "Ластик", "Квадрат", "Пр.Треугольник", "Eq.Треугольник", "Ромб"]

current_color = (0, 0, 0)
current_tool = "Карандаш"
brush_size = 5
drawing = False
start_x = 0
start_y = 0

canvas = pygame.Surface((WIDTH, HEIGHT - 80))
canvas.fill(WHITE)

def draw_toolbar():
    # Фон панели
    pygame.draw.rect(ds, GRAY, (0, 0, WIDTH, 80))
    pygame.draw.line(ds, DARK_GRAY, (0, 80), (WIDTH, 80), 2)

    for i, color in enumerate(COLORS):
        x = 10 + i * 45
        pygame.draw.rect(ds, color, (x, 10, 35, 35))
        pygame.draw.rect(ds, BLACK, (x, 10, 35, 35), 2)
        if color == current_color:
            pygame.draw.rect(ds, BLACK, (x - 3, 7, 41, 41), 3)

    for i, tool in enumerate(TOOLS):
        x = 10 + i * 130
        color = DARK_GRAY if tool == current_tool else GRAY
        pygame.draw.rect(ds, color, (x, 50, 120, 25))
        pygame.draw.rect(ds, BLACK, (x, 50, 120, 25), 1)
        text = font.render(tool, True, WHITE if tool == current_tool else BLACK)
        ds.blit(text, (x + 5, 54))

    pygame.draw.rect(ds, GRAY, (620, 10, 160, 35))
    size_text = font.render("Размер: " + str(brush_size), True, BLACK)
    ds.blit(size_text, (625, 18))

    pygame.draw.rect(ds, (255, 100, 100), (730, 20, 60, 25))
    pygame.draw.rect(ds, BLACK, (730, 20, 60, 25), 1)
    clear_text = font.render("Очистить", True, BLACK)
    ds.blit(clear_text, (733, 24))

run = True
temp_surface = None  

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            for i, color in enumerate(COLORS):
                x = 10 + i * 45
                if x < mx < x + 35 and 10 < my < 45:
                    current_color = color

            for i, tool in enumerate(TOOLS):
                x = 10 + i * 130
                if x < mx < x + 120 and 50 < my < 75:
                    current_tool = tool

            if event.button == 4:  # прокрутка вверх
                brush_size = min(brush_size + 1, 50)
            if event.button == 5:  # прокрутка вниз
                brush_size = max(brush_size - 1, 1)

            if 730 < mx < 790 and 20 < my < 45:
                canvas.fill(WHITE)

            if my > 80 and event.button == 1:
                drawing = True
                start_x = mx
                start_y = my - 80
                temp_surface = canvas.copy()

        if event.type == pygame.MOUSEBUTTONUP:
            if drawing and event.button == 1:
                mx, my = event.pos
                if my > 80:
                    end_x = mx
                    end_y = my - 80

                    if current_tool == "Прямоугольник":
                        x = min(start_x, end_x)
                        y = min(start_y, end_y)
                        w = abs(end_x - start_x)
                        h = abs(end_y - start_y)
                        pygame.draw.rect(canvas, current_color, (x, y, w, h), 2)

                    elif current_tool == "Круг":
                        cx = (start_x + end_x) // 2
                        cy = (start_y + end_y) // 2
                        r = int(((end_x - start_x)**2 + (end_y - start_y)**2)**0.5 // 2)
                        pygame.draw.circle(canvas, current_color, (cx, cy), r, 2)

                    elif current_tool=="Квадрат":
                        side = min(abs(end_x - start_x), abs(end_y - start_y))
                        pygame.draw.rect(canvas, current_color, (start_x, start_y, side, side), 2)

                    elif current_tool == "Пр.Треугольник":
                        p1=(start_x,end_y)
                        p2=(start_x,start_y)
                        p3=(end_x,end_y)
                        pygame.draw.polygon(canvas, current_color, [p1,p2,p3], 2)

                    elif current_tool == "Eq.Треугольник":
                        # Равносторонний треугольник
                        cx = (start_x + end_x) // 2
                        side = abs(end_x - start_x)
                        h = int(side * 0.866)  # высота = сторона * √3/2
                        p1 = (cx, start_y)              # верхушка
                        p2 = (cx - side // 2, start_y + h)  # левый низ
                        p3 = (cx + side // 2, start_y + h)  # правый низ
                        pygame.draw.polygon(canvas, current_color, [p1, p2, p3], 2)

                    elif current_tool == "Ромб":
                        # Ромб — 4 точки (верх, право, низ, лево)
                        cx = (start_x + end_x) // 2
                        cy = (start_y + end_y) // 2
                        p1 = (cx, start_y)   # верх
                        p2 = (end_x, cy)     # право
                        p3 = (cx, end_y)     # низ
                        p4 = (start_x, cy)   # лево
                        pygame.draw.polygon(canvas, current_color, [p1, p2, p3, p4], 2)

                drawing = False
                temp_surface = None

        # Движение мыши
        if event.type == pygame.MOUSEMOTION:
            if drawing:
                mx, my = event.pos
                if my > 80:
                    # Карандаш и ластик — рисуем сразу
                    if current_tool == "Карандаш":
                        pygame.draw.circle(canvas, current_color, (mx, my - 80), brush_size)
                    elif current_tool == "Ластик":
                        pygame.draw.circle(canvas, WHITE, (mx, my - 80), brush_size * 3)

    ds.fill(WHITE)

    # Холст
    if temp_surface and current_tool in ["Прямоугольник", "Круг", "Квадрат", "Пр.Треугольник", "Eq.Треугольник", "Ромб"]:
        # Предпросмотр фигуры
        preview = temp_surface.copy()
        mx, my = pygame.mouse.get_pos()
        end_x = mx
        end_y = my - 80

        if current_tool == "Прямоугольник":
            x = min(start_x, end_x)
            y = min(start_y, end_y)
            w = abs(end_x - start_x)
            h = abs(end_y - start_y)
            pygame.draw.rect(preview, current_color, (x, y, w, h), 2)

        elif current_tool == "Круг":
            cx = (start_x + end_x) // 2
            cy = (start_y + end_y) // 2
            r = int(((end_x - start_x)**2 + (end_y - start_y)**2)**0.5 // 2)
            if r > 0:
                pygame.draw.circle(preview, current_color, (cx, cy), r, 2)

        elif current_tool=="Квадрат":
                        side = min(abs(end_x - start_x), abs(end_y - start_y))
                        pygame.draw.rect(preview, current_color, (start_x, start_y, side, side), 2)

        elif current_tool == "Пр.Треугольник":
                        p1=(start_x,end_y)
                        p2=(start_x,start_y)
                        p3=(end_x,end_y)
                        pygame.draw.polygon(preview, current_color, [p1,p2,p3], 2)

        elif current_tool == "Eq.Треугольник":
                        # Равносторонний треугольник
                        cx = (start_x + end_x) // 2
                        side = abs(end_x - start_x)
                        h = int(side * 0.866)  # высота = сторона * √3/2
                        p1 = (cx, start_y)              # верхушка
                        p2 = (cx - side // 2, start_y + h)  # левый низ
                        p3 = (cx + side // 2, start_y + h)  # правый низ
                        pygame.draw.polygon(preview, current_color, [p1, p2, p3], 2)

        elif current_tool == "Ромб":
                        # Ромб — 4 точки (верх, право, низ, лево)
                        cx = (start_x + end_x) // 2
                        cy = (start_y + end_y) // 2
                        p1 = (cx, start_y)   # верх
                        p2 = (end_x, cy)     # право
                        p3 = (cx, end_y)     # низ
                        p4 = (start_x, cy)   # лево
                        pygame.draw.polygon(preview, current_color, [p1, p2, p3, p4], 2)

        ds.blit(preview, (0, 80))
    else:
        ds.blit(canvas, (0, 80))

    draw_toolbar()
    pygame.display.flip()
    cl.tick(60)

pygame.quit()