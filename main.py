import pygame

from simulation.environment import draw_grid
from simulation.robot import draw_robot
from simulation.obstacles import generate_obstacles

from src.perception import generate_grid
from src.path_planning import astar
from src.navigation import Robot


WIDTH = 20
HEIGHT = 12
CELL = 40

pygame.init()

screen = pygame.display.set_mode((WIDTH * CELL, HEIGHT * CELL))
pygame.display.set_caption("AI Autonomous Navigation System")


# Start and goal
start = (0, 0)
goal = (WIDTH - 1, HEIGHT - 1)


# --- Generate obstacles until valid path exists ---
path = []
attempts = 0

while len(path) == 0 and attempts < 200:

    obstacles = generate_obstacles(5, WIDTH, HEIGHT, start, goal)

    grid = generate_grid(WIDTH, HEIGHT, obstacles)

    path = astar(grid, start, goal)

    attempts += 1


if len(path) == 0:
    print("Failed to generate path. Restart program.")
    pygame.quit()
    exit()


print("Generated path:", path)


# Initialize robot
robot = Robot(start)
robot.set_path(path)


running = True

while running:

    pygame.time.delay(300)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    # Draw grid and obstacles
    draw_grid(screen, grid)

    # Draw planned path (yellow)
    for p in path:
        rect = pygame.Rect(p[0] * CELL + 10, p[1] * CELL + 10, 20, 20)
        pygame.draw.rect(screen, (255, 255, 0), rect)

    # Draw goal (green)
    goal_rect = pygame.Rect(goal[0] * CELL, goal[1] * CELL, CELL, CELL)
    pygame.draw.rect(screen, (0, 200, 0), goal_rect)

    # Move robot
    robot.move()

    # Draw robot (blue)
    draw_robot(screen, robot.position)

    pygame.display.update()

pygame.quit()