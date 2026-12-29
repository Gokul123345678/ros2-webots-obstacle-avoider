# ROS 2 Obstacle Avoiding Robot in Webots

## About this project

Imagine walking in a dark room with your hands in front of you. If your left hand feels something, you turn right. If your right hand feels something, you turn left.

My robot does the same. It has two distance sensors at the front, one on each side. It drives around a small arena and turns away when a box or a wall is close. It does not use any map.

The robot and the arena are made in Webots, which is a robot simulator.

## Tools I used

- **Ubuntu 22.04:** the operating system
- **ROS 2 Humble:** connects the parts of the robot program
- **Webots:** simulates the robot and the arena
- **webots_ros2:** connects Webots with ROS 2
- **Python:** the programming language

## Folder structure

```text
p09_webots_robot/
├── launch/
│   └── sim.launch.py       starts Webots and my programs
├── p09_webots_robot/
│   ├── __init__.py
│   ├── avoider.py          reads the sensors and decides where to turn
│   └── webots_driver.py    changes the speed command into wheel speeds
├── resource/               needed by ROS 2
├── urdf/
│   └── webots_bot.urdf     connects the sensors to ROS 2
├── worlds/
│   └── arena.wbt           the arena, the boxes and the robot
├── package.xml             project name and the packages it needs
├── setup.cfg
└── setup.py                tells ROS 2 how to install the project
```

## Step by step

**1. Install the tools** (ROS 2 Humble must already be installed)

```bash
sudo apt install git ros-humble-webots-ros2
```

**2. Download the project**

```bash
mkdir -p ~/webots_ws/src
cd ~/webots_ws/src
git clone https://github.com/Gokul123345678/ros2-webots-obstacle-avoider.git
```

**3. Build it**

```bash
cd ~/webots_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
```

**4. Run it**

```bash
source install/setup.bash
ros2 launch p09_webots_robot sim.launch.py
```

Webots opens and the blue robot starts to drive. If Webots is not installed, the terminal may ask to download it. Say yes.

**5. See what a sensor reads**

Run this in a second terminal:

```bash
source ~/webots_ws/install/setup.bash
ros2 topic echo /left_sensor --field range
```

The number is the distance in metres. It gets smaller when something is close.

## How the code works

1. The two sensors measure the distance on the left and on the right.
2. If something is closer than 0.6 m, the robot slows down and turns away from it.
3. If it is very close, the robot stops and turns on the spot.
4. When the way is free, it drives forward again.

## Author

**Gokul Parthasarathy** 
MSc Artificial Intelligence and Robotics 
University of Hertfordshire 
GitHub: [Gokul123345678](https://github.com/Gokul123345678)
