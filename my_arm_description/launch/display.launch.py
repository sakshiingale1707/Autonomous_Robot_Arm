from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():

    urdf_file = os.path.join(
        os.getenv('HOME'),
        'ros2_ws',
        'src',
        'my_arm_description',
        'urdf',
        'my_arm_description.urdf'
    )

    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    return LaunchDescription([

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_desc}],
            output='screen'
        ),

        Node(
    package='joint_state_publisher_gui',
    executable='joint_state_publisher_gui',
    parameters=[{
        'zeros': {
            'L2': 0.698132,      # 40°
            'L1End': -1.745329,  # -100° (was positive)
            '360': 0.0
        }
    }]
),

        Node(
            package='rviz2',
            executable='rviz2'
        )
    ])
