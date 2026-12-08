from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='fossbot_gesture_control',
            executable='gesture_steering',
            name='gesture_steering',
            output='screen',
            parameters=[{'use_sim_time': True}],
        ),
        Node(
            package='fossbot_educational_description',
            executable='dashboard',
            name='dashboard',
            output='screen',
            parameters=[{'use_sim_time': True}],
        ),
        ])
