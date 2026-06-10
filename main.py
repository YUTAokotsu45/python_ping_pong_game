import pygame
import random

pygame.init()
fps = pygame.time.Clock()

map_grid = [
    [2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [0.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0.75],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3]
]

map_size = 25

win = pygame.display.set_mode((725, 525))
pygame.display.set_caption("Ping Pong game")


class Player_class:
    def __init__(self, rect, surface, color, speed):
        self.rect = rect
        self.surface = surface
        self.speed = speed
        self.color = color

    def drawing_on_screen(self):
        pygame.draw.rect(self.surface, self.color, self.rect)

    def keys_mouveset(self, k1, k2, min_y, max_y):
        keys = pygame.key.get_pressed()
        y_axis = keys[k1] - keys[k2]
        self.rect.y += y_axis * self.speed
        self.rect.y = max(min_y, min(self.rect.y, max_y))


ball_vx = random.choice([-6, 6])
ball_vy = random.choice([-6, 6])
winner = None

def LogicBall_moves(rect, surface):
    global ball_vx, ball_vy, winner

    if winner:
        font = pygame.font.SysFont("Arial", 32)
        surf = font.render(winner, True, (0, 0, 0))
        surface.blit(surf, (300, 300))
        return

    rect.x += ball_vx
    rect.y += ball_vy

    if rect.colliderect(rect_1):
        ball_vx = abs(ball_vx)

    if rect.colliderect(rect_2):
        ball_vx = -abs(ball_vx)

    if rect.collidelist(HitBox_top) != -1:
        ball_vy = abs(ball_vy)

    if rect.collidelist(HitBox_bot) != -1:
        ball_vy = -abs(ball_vy)

    if rect.collidelist(HitBoxWin1) != -1:
        winner = "Player 2 wins!"

    if rect.collidelist(HitBoxWin2) != -1:
        winner = "Player 1 wins!"


rect_1 = pygame.Rect(map_size, 30, 10, 100)
rect_2 = pygame.Rect(win.get_width() - (map_size + 10), 30, 10, 100)
rect_ball = pygame.Rect(win.get_width() // 2, win.get_height() // 2, 15, 15)

player_1 = Player_class(rect_1, win, (255, 255, 255), 7)
player_2 = Player_class(rect_2, win, (255, 255, 255), 7)

HitBox_top = []
HitBox_bot = []
HitBoxWin1 = []
HitBoxWin2 = []

for y, row in enumerate(map_grid):
    for x, tile in enumerate(row):
        match tile:
            case 2:
                HitBox_top.append(pygame.Rect(x * map_size, y * map_size, map_size, map_size))
            case 3:
                HitBox_bot.append(pygame.Rect(x * map_size, y * map_size, map_size, map_size))
            case 0.5:
                HitBoxWin1.append(pygame.Rect(x * map_size, y * map_size, map_size, map_size))
            case 0.75:
                HitBoxWin2.append(pygame.Rect(x * map_size, y * map_size, map_size, map_size))

run = True
started = False
onced = 0

while run:
    fps.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    win.fill((173, 216, 230))

    player_1.keys_mouveset(pygame.K_s, pygame.K_z, map_size, win.get_height() - rect_1.height - map_size)
    player_2.keys_mouveset(pygame.K_DOWN, pygame.K_UP, map_size, win.get_height() - rect_2.height - map_size)

    key = pygame.key.get_pressed()

    if key[pygame.K_SPACE] and onced == 0:
        started = True
        onced += 1

    match started:
        case True: LogicBall_moves(rect_ball, win)

    player_1.drawing_on_screen()
    player_2.drawing_on_screen()
    pygame.draw.rect(win, (0, 0, 255), rect_ball)

    pygame.display.update()

pygame.quit()
