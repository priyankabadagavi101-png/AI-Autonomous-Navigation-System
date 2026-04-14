# AI-Based Autonomous Navigation System

## Overview

This project demonstrates a **grid-based autonomous navigation system** built using Python.
A virtual robot navigates through an environment while **avoiding obstacles and reaching a goal location** using the **A* path planning algorithm**.

The system simulates the core components used in real autonomous robots and vehicles such as:

* Environment perception
* Path planning
* Navigation control
* Obstacle avoidance
* Simulation visualization

The robot analyzes a grid map, computes the shortest path using **A***, and autonomously moves toward the goal while avoiding obstacles.

---

## Key Features

* Grid-based environment simulation
* Random obstacle generation
* A* path planning algorithm
* Autonomous robot navigation
* Real-time visualization using Pygame
* Modular code structure for easy understanding

---

## Technologies Used

* Python
* Pygame
* NumPy
* A* Path Planning Algorithm

---

## System Architecture

Environment
↓
Perception (Grid Map)
↓
Path Planning (A* Algorithm)
↓
Navigation Controller
↓
Robot Movement Simulation

---

## Project Structure

```
AI-Autonomous-Navigation-System
│
├── src
│   ├── perception.py
│   ├── navigation.py
│   └── path_planning.py
│
├── simulation
│   ├── environment.py
│   ├── robot.py
│   └── obstacles.py
│
├── images
│   ├── environment.png
│   ├── path_planning.png
│   └── navigation_result.png
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How the System Works

1. The environment is represented as a **grid map**.
2. Obstacles are randomly placed in the grid.
3. The robot perceives the environment through a **grid representation**.
4. The **A* path planning algorithm** computes the shortest path to the goal.
5. The robot moves step-by-step along the computed path.
6. The entire process is visualized using **Pygame simulation**.

---

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/AI-Autonomous-Navigation-System.git
cd AI-Autonomous-Navigation-System
```

Create a virtual environment:

```
python -m venv venv
```

Activate the virtual environment:

Windows

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Run the Simulation

Start the navigation simulation:

```
python main.py
```

A simulation window will appear where the robot navigates toward the goal while avoiding obstacles.

---

## Example Output

### Environment

![Environment](images/environment.png)

### Path Planning

![Path Planning](images/path_planning.png)

### Navigation Result

![Navigation Result](images/navigation_result.png)

---

## Learning Outcomes

Through this project the following concepts are demonstrated:

* Autonomous robot navigation
* Grid-based environment modeling
* A* path planning algorithm
* Obstacle avoidance
* Simulation of robotics systems
* Python-based AI system implementation

---

## Possible Future Improvements

* Dynamic obstacle handling
* Real-time path replanning
* Reinforcement learning navigation
* Integration with robotics simulators like **CARLA** or **ROS**
* Sensor simulation for real-world robotics

---

## Author

Priyanka Badagavi
Electronics & Communication Engineering Student

GitHub: https://github.com/priyankabadagavi101-png
