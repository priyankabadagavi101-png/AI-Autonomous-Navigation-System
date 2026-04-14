import random

def generate_obstacles(count, width, height, start, goal):

    obstacles = []

    while len(obstacles) < count:

        x = random.randint(0, width-1)
        y = random.randint(0, height-1)

        if (x, y) != start and (x, y) != goal:
            if (x, y) not in obstacles:
                obstacles.append((x, y))

    return obstacles