# Autonomous Robot Arm

A ROS 2 robotic arm simulation and motion-planning project containing the robot description and a MoveIt 2 configuration.

## Demo

![Robotic arm simulation in RViz](media/robotic-arm-demo.gif)

### full demonstration video

https://github.com/user-attachments/assets/167dc8bd-f7b7-49f1-980f-9afd1778ea9b


The demonstration shows the MoveIt/RViz simulation starting and the arm moving through planned poses. This is a software simulation recording, not a physical-robot demonstration.

## Repository contents

```text
Autonomous_Robot_Arm/
├── my_arm_description/
│   ├── launch/
│   ├── meshes/
│   ├── urdf/
│   ├── worlds/
│   ├── CMakeLists.txt
│   └── package.xml
│
├── my_arm_moveit_config_new/
│   ├── config/
│   ├── launch/
│   ├── .setup_assistant
│   ├── CMakeLists.txt
│   └── package.xml
│
└── media/
    ├── robotic-arm-demo.gif
    └── robotic-arm-demo.mp4
```

### `my_arm_description`

Contains the robot's URDF model, STL mesh assets, launch files, and a Gazebo world file.

### `my_arm_moveit_config_new`

Contains the MoveIt 2 configuration, including the robot Xacro, SRDF, joint limits, kinematics settings, controller configuration, RViz configuration, and launch files.

## Software

- Ubuntu 22.04
- ROS 2 Humble
- MoveIt 2 for ROS 2 Humble
- `colcon` build tools
- `rosdep`

Install ROS 2 Humble and MoveIt 2 before building this workspace.

## Build

The following commands use a separate workspace so this repository can be built without replacing packages in an existing ROS 2 workspace.

```bash
mkdir -p ~/autonomous_arm_ws/src
cd ~/autonomous_arm_ws/src
git clone https://github.com/sakshiingale1707/Autonomous_Robot_Arm.git

cd ~/autonomous_arm_ws
source /opt/ros/humble/setup.bash

rosdep update
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install

source install/setup.bash
```

If `rosdep` has not been initialized on your machine, initialize it once using the ROS 2 installation instructions before running `rosdep update` and the dependency-install command.

## Run the MoveIt demo

After building and sourcing the workspace:

```bash
ros2 launch my_arm_moveit_config_new demo.launch.py
```

This launches the configured MoveIt/RViz demo. Use the MotionPlanning panel in RViz to inspect the planning group and plan or execute simulated motions.

## Notes

- The repository currently contains the robot description and MoveIt configuration packages.
- The demonstration video records the software simulation in RViz.
- Hardware drivers, camera-based perception, and a complete autonomous pick-and-place pipeline are not represented as completed features in this repository.

## Repository

[Autonomous_Robot_Arm on GitHub](https://github.com/sakshiingale1707/Autonomous_Robot_Arm)
