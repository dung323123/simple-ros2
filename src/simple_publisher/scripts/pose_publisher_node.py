#!/usr/bin/python3

"""
Velocity Publisher Node demonstrating inheritance in ROS2.

This module showcases:
- Python OOD inheritance from SimplePublisher
- geometry_msgs/Twist messages
- Method overriding
- Multiple message types
"""

import math
from typing import Optional
import rclpy
from rclpy.publisher import Publisher
from geometry_msgs.msg import Twist

# Import the parent class
from publisher_node import SimplePublisher


class VelocityPublisher(SimplePublisher):
    """
    Velocity publisher class demonstrating inheritance and method overriding.

    This class shows:
    - Inheritance from SimplePublisher
    - Method overriding (setup_node, publish_message)
    - Working with geometry_msgs/Twist
    - Adding a second publisher to existing functionality
    - Calling parent methods with super()
    """

    def __init__(self, node_name: str = "velocity_publisher") -> None:
        """
        Initialize the VelocityPublisher.

        Args:
            node_name: Name of the ROS2 node (default: "velocity_publisher")
        """
        # Initialize additional attributes before calling parent
        self._twist_publisher: Optional[Publisher] = None
        self._angle: float = 0.0

        # Call parent constructor
        super().__init__(node_name)

    def setup_node(self) -> None:
        """
        Override parent's setup_node to add velocity publishing.

        Demonstrates:
        - Method overriding
        - Calling parent method with super()
        - Adding additional functionality
        """
        # Call parent setup method to get the string publisher and timer
        super().setup_node()

        # Add twist publisher for velocity commands
        self._twist_publisher = self.create_publisher(
            Twist,
            'cmd_vel',
            10  # Queue size
        )

        self.get_logger().info("Added velocity publisher")
        self.get_logger().info("Publishing velocities on /cmd_vel")

    def publish_message(self) -> None:
        """
        Override parent's publish_message to also publish velocities.

        Demonstrates:
        - Method overriding
        - Calling parent method
        - Publishing multiple message types
        - Working with geometry_msgs/Twist
        """
        # Call parent method to publish string message
        super().publish_message()

        # Create and publish velocity command
        self.publish_velocity()

    def publish_velocity(self) -> None:
        """
        Publish a velocity command showing circular motion.

        Demonstrates:
        - geometry_msgs/Twist message creation
        - Simple robotics concepts (linear/angular velocity)
        - Mathematical calculations for circular motion
        """
        if self._twist_publisher is None:
            return

        # Create Twist message
        twist = Twist()

        # Set linear velocity (constant forward speed)
        twist.linear.x = 1.0  # m/s forward
        twist.linear.y = 0.0
        twist.linear.z = 0.0

        # Set angular velocity (sinusoidal turning)
        twist.angular.x = 0.0
        twist.angular.y = 0.0
        twist.angular.z = 0.5 * math.sin(self._angle)  # rad/s turning

        # Publish the velocity command
        self._twist_publisher.publish(twist)

        # Log the velocity command
        self.get_logger().info(
            f"Published velocity: linear_x={twist.linear.x:.2f} m/s, "
            f"angular_z={twist.angular.z:.2f} rad/s"
        )

        # Update angle for next iteration
        self._angle += 0.1
        if self._angle > 2 * math.pi:
            self._angle = 0.0

    def cleanup(self) -> None:
        """
        Override cleanup to handle velocity publisher cleanup.

        Demonstrates:
        - Method overriding
        - Calling parent cleanup
        - Proper resource management
        """
        self.get_logger().info("Cleaning up velocity publisher...")

        # Publisher is automatically destroyed when node is destroyed
        self._twist_publisher = None

        # Call parent cleanup
        super().cleanup()


def main(args=None) -> None:
    """
    Main function for the velocity publisher.

    Shows the same pattern as the parent class but with
    a different node type.
    """
    rclpy.init(args=args)

    try:
        # Create velocity publisher object (demonstrates inheritance)
        velocity_publisher = VelocityPublisher()

        # Start the node
        rclpy.spin(velocity_publisher)

    except KeyboardInterrupt:
        print("Keyboard interrupt received")

    except Exception as e:
        print(f"Error occurred: {e}")

    finally:
        # Cleanup and shutdown
        if 'velocity_publisher' in locals():
            velocity_publisher.cleanup()
        rclpy.shutdown()


if __name__ == '__main__':
    main()