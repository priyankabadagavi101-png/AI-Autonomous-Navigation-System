import pygame

CELL = 40

def draw_grid(screen,grid):

    rows = len(grid)
    cols = len(grid[0])

    for y in range(rows):
        for x in range(cols):

            rect = pygame.Rect(x*CELL,y*CELL,CELL,CELL)

            if grid[y][x] == 1:
                pygame.draw.rect(screen,(200,0,0),rect)
            else:
                pygame.draw.rect(screen,(230,230,230),rect)

            pygame.draw.rect(screen,(50,50,50),rect,1)