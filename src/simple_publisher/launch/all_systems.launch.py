#!/usr/bin/env python3

"""
Complete system launch file that starts all publishers and subscribers.

This demonstrates:
- Launching multiple nodes of different types
- Setting different parameters for each node
- Organizing a complex ROS2 system
- Clear visual distinction between node outputs
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """
    Generate the launch description for all system nodes.

    Returns:
        LaunchDescription: The launch description containing all nodes
    """
    return LaunchDescription([
        # Simple Publisher node
        Node(
            package='simple_publisher',
            executable='publisher_node.py',
            name='simple_publisher_node',
            output='screen'
        ),

        # Velocity Publisher node (inherits from SimplePublisher)
        Node(
            package='simple_publisher',
            executable='pose_publisher_node.py',
            name='velocity_publisher_node',
            output='screen'
        ),

        # Simple Subscriber node with green color for string messages
        Node(
            package='simple_subscriber',
            executable='subscriber_node.py',
            name='simple_subscriber_node',
            output='screen',
            parameters=[
                {'display_color': 'green'},
                {'message_prefix': 'STRING MSG: '},
                {'detailed_logging': False},
            ]
        ),

        # Velocity Subscriber node with blue color for velocity messages
        Node(
            package='simple_subscriber',
            executable='velocity_subscriber_node.py',
            name='velocity_subscriber_node',
            output='screen',
            parameters=[
                {'display_color': 'blue'},
                {'message_prefix': 'VELOCITY MSG: '},
                {'detailed_logging': False},
            ]
        )
    ])