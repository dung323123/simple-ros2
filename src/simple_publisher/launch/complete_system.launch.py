#!/usr/bin/env python3

"""
Complete system launch file that starts both publisher and subscriber.

This demonstrates:
- Launching multiple nodes in one file
- Setting custom parameters for nodes
- Organizing a complete ROS2 system
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate the launch description for the complete system.

    Returns:
        LaunchDescription: The launch description containing both nodes
    """
    return LaunchDescription([
        # Publisher node
        Node(
            package='simple_publisher',
            executable='publisher_node.py',
            name='simple_publisher_node',
            output='screen'
        ),

        # Subscriber node with custom parameters
        Node(
            package='simple_subscriber',
            executable='subscriber_node.py',
            name='simple_subscriber_node',
            output='screen',
            parameters=[
                {'display_color': 'red'},
                {'message_prefix': 'My cool message: '},
                {'detailed_logging': False},
            ]
        )
    ])