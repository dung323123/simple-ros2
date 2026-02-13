#!/usr/bin/env python3

"""
Launch file for the velocity_subscriber demonstrating inheritance.

This demonstrates:
- Launching inherited subscriber nodes
- Multiple launch files for different node types
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate the launch description for the velocity subscriber node.

    Returns:
        LaunchDescription: The launch description containing the velocity subscriber
    """
    return LaunchDescription([
        Node(
            package='simple_subscriber',
            executable='velocity_subscriber_node.py',
            name='velocity_subscriber_node',
            output='screen',
            parameters=[
                # Example of setting parameters for inherited node
                {'display_color': 'cyan'},
                {'message_prefix': 'VELOCITY'},
                {'detailed_logging': True},
            ]
        )
    ])