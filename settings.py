import pygame
pygame.init()
WIDTH = 600
HEIGHT = 570

FPS = 60

RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
YELLOW = (255,255,0)
WHITE = (255,255,255)
BLACK = (0,0,0)
BG_COLOR = BLACK
FONT_SIZE = 40
FONT = pygame.font.SysFont('comicscan', FONT_SIZE, True, False)


PLAYER_VEL = 2
BULLET_VEL = 10
ENEMY_BULLET_VEL = 8
BULLET_WIDTH = 2
BULLET_HEIGHT = 5
BULLET_COLOR = YELLOW
ENEMY_VEL = 1

ENEMY_SYMPOLS_CHIP_COLORS = {
    '1' : 'blue',
    '2' : 'pinck',
    '3' : 'red',
    '4' : 'king'
}