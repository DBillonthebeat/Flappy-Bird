from pygame import *
from random import randint

init()
window_size = 1200, 800
window = display.set_mode(window_size)
clock = time.Clock()

# Загружаем картинку птички (файл должен лежать рядом с кодом)
bird_img = image.load("bird.png").convert_alpha()
bird_img = transform.scale(bird_img, (100, 100))  # подгоняем размер

player_rect = bird_img.get_rect(topleft=(150, window_size[1]//2-100))

def generate_pipes(count, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    start_x = window_size[0]
    for i in range(count):
        height = randint(min_height, max_height)
        top_pipe = Rect(start_x, 0, pipe_width, height)
        bottom_pipe = Rect(start_x, height + gap, pipe_width, window_size[1] - (height + gap))
        pipes.extend([top_pipe, bottom_pipe])
        start_x += distance
    return pipes

pies = generate_pipes(150)
main_font = font.Font(None, 100)
score = 0
lose = False
y_vel = 2

def draw_pipe(surface, rect):
    draw.rect(surface, (0, 180, 0), rect)
    draw.rect(surface, (0, 120, 0), (rect.x + 10, rect.y, rect.w - 10, rect.h))
    draw.rect(surface, (0, 100, 0), (rect.x, rect.y, rect.w, 10))

# ---------------- Головний цикл ----------------
while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    window.fill((135, 206, 235))  # фон
    window.blit(bird_img, player_rect)  # рисуем птичку

    for pie in pies[:]:
        if not lose:
            pie.x -= 10
        draw_pipe(window, pie)

        if pie.x <= -100:
            pies.remove(pie)
            score += 0.5

        if player_rect.colliderect(pie):
            lose = True

    if len(pies) < 8:
        pies.extend(generate_pipes(150))

    score_text = main_font.render(f'{int(score)}', 1, 'black')
    center_text = window_size[0]//2 - score_text.get_rect().w
    window.blit(score_text, (center_text, 40))

    display.update()
    clock.tick(60)

    keys = key.get_pressed()
    if not lose:
        if keys[K_w]:
            player_rect.y -= 15
        if keys[K_s]:
            player_rect.y += 15

    if keys[K_r] and lose:
        lose = False
        score = 0
        pies = generate_pipes(150)
        player_rect.y = window_size[1]//2-100
        y_vel = 2

    if player_rect.y >= window_size[1] - player_rect.h:
        lose = True

    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1
