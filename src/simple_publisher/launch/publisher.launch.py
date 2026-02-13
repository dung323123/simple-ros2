#!/usr/bin/env python3

"""
Launch file for the simple_publisher package.

This demonstrates:
- ROS2 launch file structure
- Node launching with parameters
- Python launch file syntax
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate the launch description for the publisher node.

    Returns:
        LaunchDescription: The launch description containing all nodes to start
    """
    return LaunchDescription([
        Node(
            package='simple_publisher',
            executable='publisher_node.py',
            name='simple_publisher_node',
            output='screen',
            parameters=[
                # Add parameters here if needed
            ],
            remappings=[
                # Add topic remappings here if needed
                # ('/chatter', '/my_custom_topic'),
            ]
        )
    ])