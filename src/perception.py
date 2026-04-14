import numpy as np

def generate_grid(width,height,obstacles):

    grid = np.zeros((height,width))

    for obs in obstacles:
        x,y = obs
        grid[y][x] = 1

    return grid