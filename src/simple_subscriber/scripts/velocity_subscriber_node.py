#!/usr/bin/python3

"""
Velocity Subscriber Node demonstrating inheritance in ROS2.

This module showcases:
- Python OOD inheritance from SimpleSubscriber
- geometry_msgs/Twist message handling
- Multiple subscription management
- Method overriding with super() calls
"""

from typing import Optional
import rclpy
from rclpy.subscription import Subscription
from geometry_msgs.msg import Twist

# Import the parent class
from subscriber_node import SimpleSubscriber


class VelocitySubscriber(SimpleSubscriber):
    """
    Velocity subscriber class demonstrating inheritance and method overriding.

    This class shows:
    - Inheritance from SimpleSubscriber
    - Method overriding (setup_node)
    - Working with geometry_msgs/Twist
    - Multiple subscribers in one node
    - Calling parent methods with super()
    """

    def __init__(self, node_name: str = "velocity_subscriber") -> None:
        """
        Initialize the VelocitySubscriber.

        Args:
            node_name: Name of the ROS2 node (default: "velocity_subscriber")
        """
        # Initialize additional attributes before calling parent
        self._twist_subscription: Optional[Subscription] = None
        self._velocity_count: int = 0

        # Call parent constructor
        super().__init__(node_name)

    def setup_node(self) -> None:
        """
        Override parent's setup_node to add velocity subscription.

        Demonstrates:
        - Method overriding
        - Calling parent method with super()
        - Adding additional functionality
        """
        # Call parent setup method to get the string subscriber
        super().setup_node()

        # Add twist subscriber for velocity commands
        self._twist_subscription = self.create_subscription(
            Twist,
            'cmd_vel',
            self.velocity_callback,
            10  # Queue size
        )

        # Prevent unused variable warning
        self._twist_subscription

        self.get_logger().info("Added velocity subscriber")
        self.get_logger().info("Subscribed to topic: /cmd_vel")

    def velocity_callback(self, msg: Twist) -> None:
        """
        Callback function for velocity messages.

        Args:
            msg: The received Twist message

        Demonstrates:
        - Additional callback implementation
        - Geometry message handling
        - Vector magnitude calculations
        - Parameter usage in inherited callback
        """
        # Increment velocity message counter
        self._velocity_count += 1

        # Get current parameter values (inherited from parent)
        color = self.get_parameter('display_color').get_parameter_value().string_value
        prefix = self.get_parameter('message_prefix').get_parameter_value().string_value

        # Extract velocity components
        linear_x = msg.linear.x
        linear_y = msg.linear.y
        angular_z = msg.angular.z

        # Calculate velocity magnitudes
        linear_speed = (linear_x**2 + linear_y**2)**0.5

        # Format velocity message
        velocity_message = (
            f"{prefix} velocity #{self._velocity_count}: "
            f"linear=({linear_x:.2f}, {linear_y:.2f}) m/s, "
            f"angular={angular_z:.2f} rad/s, "
            f"speed={linear_speed:.2f} m/s"
        )

        # Use inherited color formatting method
        colored_message = self.format_colored_text(velocity_message, color)

        # Print colored message to console
        print(colored_message)

        # Also log normally for ROS2 logging system
        self.get_logger().info(velocity_message)

        # Additional analysis based on velocity
        if linear_speed > 0.5:
            status_msg = "Robot moving fast!"
        elif linear_speed > 0.1:
            status_msg = "Robot moving slowly"
        else:
            status_msg = "Robot stationary"

        if abs(angular_z) > 0.1:
            status_msg += " and turning"

        colored_status = self.format_colored_text(f"  Status: {status_msg}", color)
        print(colored_status)
        self.get_logger().info(f"  Status: {status_msg}")

    def get_velocity_count(self) -> int:
        """
        Get the total number of velocity messages received.

        Returns:
            int: Total number of velocity messages received

        Demonstrates:
        - Additional getter method
        - Encapsulation of new attributes
        """
        return self._velocity_count

    def cleanup(self) -> None:
        """
        Override cleanup to handle velocity subscription cleanup.

        Demonstrates:
        - Method overriding
        - Calling parent cleanup
        - Proper resource management
        """
        self.get_logger().info("Cleaning up velocity subscriber...")

        # Subscription is automatically destroyed when node is destroyed
        self._twist_subscription = None

        # Call parent cleanup
        super().cleanup()


def main(args=None) -> None:
    """
    Main function for the velocity subscriber.

    Shows the same pattern as the parent class but with
    a different node type that handles multiple message types.
    """
    rclpy.init(args=args)

    try:
        # Create velocity subscriber object (demonstrates inheritance)
        velocity_subscriber = VelocitySubscriber()

        # Start the node (this will block until Ctrl+C)
        rclpy.spin(velocity_subscriber)

    except KeyboardInterrupt:
        print("Keyboard interrupt received")

    except Exception as e:
        print(f"Error occurred: {e}")

    finally:
        # Cleanup and shutdown
        if 'velocity_subscriber' in locals():
            velocity_subscriber.cleanup()
            print(f"Total messages received: {velocity_subscriber.get_message_count()}")
            print(f"Total velocities received: {velocity_subscriber.get_velocity_count()}")
        rclpy.shutdown()


if __name__ == '__main__':
    main()