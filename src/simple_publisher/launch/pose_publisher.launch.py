#!/usr/bin/env python3

"""
Launch file for the velocity_publisher demonstrating inheritance.

This demonstrates:
- Launching nodes that inherit from other nodes
- Multiple launch files in one package
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate the launch description for the velocity publisher node.

    Returns:
        LaunchDescription: The launch description containing the velocity publisher
    """
    return LaunchDescription([
        Node(
            package='simple_publisher',
            executable='pose_publisher_node.py',
            name='velocity_publisher_node',
            output='screen',
            parameters=[
                # Add parameters here if needed
            ],
            remappings=[
                # Add topic remappings here if needed
            ]
        )
    ])