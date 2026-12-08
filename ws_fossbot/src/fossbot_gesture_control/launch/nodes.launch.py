from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import LaunchConfigurationEquals
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('mode', default_value='gesture',
                              description='Steering mode: gesture or click'),
        Node(
            package='fossbot_gesture_control',
            executable='gesture_steering',
            name='gesture_steering',
            output='screen',
            parameters=[{'use_sim_time': True}],
            condition=LaunchConfigurationEquals('mode', 'gesture'),
        ),
        Node(
            package='fossbot_gesture_control',
            executable='click_steering',
            name='click_steering',
            output='screen',
            parameters=[{'use_sim_time': True, 'speed': 0.2}],
            condition=LaunchConfigurationEquals('mode', 'click'),
        ),
        Node(
            package='fossbot_educational_description',
            executable='dashboard',
            name='dashboard',
            output='screen',
            parameters=[{'use_sim_time': True}],
        ),
    ])