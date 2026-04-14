import pygame

CELL = 40

def draw_robot(screen,position):

    x,y = position

    rect = pygame.Rect(x*CELL,y*CELL,CELL,CELL)

    pygame.draw.rect(screen,(0,120,255),rect)