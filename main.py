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


# Start and goal positions
start = (0, 0)
goal = (WIDTH - 1, HEIGHT - 1)


# Generate obstacles
obstacles = generate_obstacles(5, WIDTH, HEIGHT, start, goal)

# Create perception grid
grid = generate_grid(WIDTH, HEIGHT, obstacles)

# Compute A* path
path = astar(grid, start, goal)

print("Generated path:", path)

# Safety check
if not path:
    print("No path found. Restart program.")
    pygame.quit()
    exit()


# Initialize robot
robot = Robot(start)
robot.set_path(path)


running = True
running = True
pause_time = 3000  # 3 seconds pause
start_time = pygame.time.get_ticks()

while running:

    pygame.time.delay(200)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    # Draw environment
    draw_grid(screen, grid)

    # Draw path
    for p in path:
        center_x = p[0] * CELL + CELL // 2
        center_y = p[1] * CELL + CELL // 2
        pygame.draw.circle(screen, (255, 255, 0), (center_x, center_y), 8)

    # Draw goal
    goal_rect = pygame.Rect(goal[0] * CELL, goal[1] * CELL, CELL, CELL)
    pygame.draw.rect(screen, (0, 200, 0), goal_rect)

    # Draw start
    start_rect = pygame.Rect(start[0] * CELL, start[1] * CELL, CELL, CELL)
    pygame.draw.rect(screen, (0, 255, 255), start_rect)

    # Move robot ONLY after pause
    if pygame.time.get_ticks() - start_time > pause_time:
        robot.move()

    draw_robot(screen, robot.position)

    pygame.display.update()