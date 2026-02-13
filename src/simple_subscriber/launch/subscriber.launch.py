#!/usr/bin/env python3

"""
Launch file for the simple_subscriber package.

This demonstrates:
- ROS2 launch file structure for subscribers
- Node launching with parameters
- Python launch file syntax
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate the launch description for the subscriber node.

    Returns:
        LaunchDescription: The launch description containing the subscriber node
    """
    return LaunchDescription([
        Node(
            package='simple_subscriber',
            executable='subscriber_node.py',
            name='simple_subscriber_node',
            output='screen',
            parameters=[
                # Example of setting parameters in launch file
                {'display_color': 'green'},
                {'message_prefix': 'GOT'},
                {'detailed_logging': True},
            ],
            remappings=[
                # Add topic remappings here if needed
                # ('/chatter', '/my_custom_topic'),
            ]
        )
    ])