import numpy as np

def generate_grid(width, height, obstacles):

    grid = np.zeros((height, width))

    for (x, y) in obstacles:

        if 0 <= x < width and 0 <= y < height:
            grid[y][x] = 1

    return grid