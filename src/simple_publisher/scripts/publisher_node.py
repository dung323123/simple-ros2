#!/usr/bin/python3

"""
Simple Publisher Node demonstrating Object-Oriented Design in ROS2.

This module showcases:
- Python OOD concepts: classes, inheritance, typing
- ROS2 publisher functionality
- Inheritance from ROS2 Node class
"""

from typing import Optional
import rclpy
from rclpy.node import Node
from rclpy.publisher import Publisher
from rclpy.timer import Timer
from std_msgs.msg import String


class SimplePublisher(Node):
    """
    Simple publisher class demonstrating OOD principles.

    This class shows:
    - Inheritance from rclpy.Node
    - Type hints for all methods and attributes
    - Constructor usage with super()
    - Class member organization
    """

    def __init__(self, node_name: str = "simple_publisher") -> None:
        """
        Initialize the SimplePublisher.

        Args:
            node_name: Name of the ROS2 node (default: "simple_publisher")
        """
        # Call parent constructor (Node.__init__)
        super().__init__(node_name)

        # Class attributes with type hints
        self._publisher: Optional[Publisher] = None
        self._timer: Optional[Timer] = None
        self._message_count: int = 0

        # Setup the node
        self.setup_node()

    def setup_node(self) -> None:
        """
        Setup the publisher and timer.

        Demonstrates:
        - ROS2 publisher creation
        - Timer setup for periodic publishing
        - Topic naming conventions
        """
        # Create publisher for String messages on 'chatter' topic
        self._publisher = self.create_publisher(
            String,
            'chatter',
            10  # Queue size
        )

        # Create timer that calls publish_message every 1.0 seconds
        self._timer = self.create_timer(
            1.0,  # Timer period in seconds
            self.publish_message
        )

        self.get_logger().info(
            f"Publisher node '{self.get_name()}' started"
        )
        self.get_logger().info("Publishing to topic: /chatter")

    def publish_message(self) -> None:
        """
        Callback function called by the timer.

        Demonstrates:
        - Message creation and publishing
        - String formatting
        - Logging in ROS2
        """
        # Create and populate message
        msg = String()
        msg.data = f"Hello World! Message #{self._message_count}"

        # Publish the message
        if self._publisher is not None:
            self._publisher.publish(msg)
            self._message_count += 1

    def cleanup(self) -> None:
        """
        Cleanup resources before shutdown.

        Demonstrates proper resource management.
        """
        self.get_logger().info("Cleaning up publisher node...")

        # Destroy timer
        if self._timer is not None:
            self._timer.destroy()

        # Publisher is automatically destroyed when node is destroyed


def main(args=None) -> None:
    """
    Main function demonstrating object creation and usage.

    This shows:
    - ROS2 initialization
    - Object instantiation
    - Exception handling
    - Resource cleanup
    """
    # Initialize ROS2
    rclpy.init(args=args)

    try:
        # Create publisher object (demonstrates object vs class)
        publisher = SimplePublisher()

        # Start the node (this will block until Ctrl+C)
        rclpy.spin(publisher)

    except KeyboardInterrupt:
        print("Keyboard interrupt received")

    except Exception as e:
        print(f"Error occurred: {e}")

    finally:
        # Cleanup and shutdown
        if 'publisher' in locals():
            publisher.cleanup()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
