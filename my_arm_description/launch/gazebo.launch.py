#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

import os


def generate_launch_description():

    # =====================================================
    # PACKAGE DIRECTORY
    # =====================================================

    package_dir = get_package_share_directory(
        'my_arm_description'
    )

    # =====================================================
    # URDF FILE
    # =====================================================

    urdf_file = os.path.join(
        package_dir,
        'urdf',
        'my_arm_description.urdf'
    )

    with open(urdf_file, 'r') as file:
        robot_desc = file.read()

    # =====================================================
    # DISASTER WORLD FILE
    # =====================================================

    world_file = os.path.join(
        package_dir,
        'worlds',
        'disaster_world.world'
    )

    # =====================================================
    # ROBOT STATE PUBLISHER
    # =====================================================

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',

        parameters=[
            {
                'robot_description': robot_desc,
                'use_sim_time': True
            }
        ],

        output='screen'
    )

    # =====================================================
    # START GAZEBO WITH DISASTER WORLD
    # =====================================================

    gazebo = ExecuteProcess(

        cmd=[
            'gazebo',
            '--verbose',

            # Load our custom disaster environment
            world_file,

            # Enable ROS 2 Gazebo factory
            '-s',
            'libgazebo_ros_factory.so'
        ],

        output='screen'
    )

    # =====================================================
    # SPAWN DRONE
    # =====================================================

    spawn_robot = Node(

        package='gazebo_ros',

        executable='spawn_entity.py',

        arguments=[
            '-entity',
            'my_robot',

            '-topic',
            'robot_description',

            # Initial drone position
            '-x',
            '0',

            '-y',
            '0',

            '-z',
            '3'
        ],

        output='screen'
    )

    # =====================================================
    # LAUNCH EVERYTHING
    # =====================================================

    return LaunchDescription([

        # Start Gazebo
        gazebo,

        # Publish robot TF and description
        robot_state_publisher,

        # Spawn drone 3 meters above ground
        spawn_robot

    ])
