#!/usr/bin/python3

"""
Simple Subscriber Node demonstrating Object-Oriented Design in ROS2.

This module showcases:
- Python OOD concepts: classes, inheritance, typing
- ROS2 subscriber functionality
- Callback functions and message handling
- ROS2 parameters for configuration
"""

from typing import Optional
import rclpy
from rclpy.node import Node
from rclpy.subscription import Subscription
from std_msgs.msg import String


class SimpleSubscriber(Node):
    """
    Simple subscriber class demonstrating OOD principles.

    This class shows:
    - Inheritance from rclpy.Node
    - Type hints for all methods and attributes
    - Constructor usage with super()
    - Callback function implementation
    - Message handling
    - ROS2 parameter usage
    """

    def __init__(self, node_name: str = "simple_subscriber") -> None:
        """
        Initialize the SimpleSubscriber.

        Args:
            node_name: Name of the ROS2 node (default: "simple_subscriber")
        """
        # Call parent constructor (Node.__init__)
        super().__init__(node_name)

        # Class attributes with type hints
        self._subscription: Optional[Subscription] = None
        self._message_count: int = 0

        # Setup parameters first
        self.setup_parameters()

        # Setup the node
        self.setup_node()

    def setup_parameters(self) -> None:
        """
        Setup ROS2 parameters for the node.

        Demonstrates:
        - Parameter declaration with default values
        - Parameter type specification
        - Parameter descriptions for documentation
        """
        # Declare parameter for display color
        self.declare_parameter(
            'display_color',
            'white',  # Default value
            # Parameter description (optional but good practice)
        )

        # Declare parameter for message prefix
        self.declare_parameter(
            'message_prefix',
            'RECEIVED',  # Default value
        )

        # Declare parameter for detailed logging
        self.declare_parameter(
            'detailed_logging',
            True,  # Default value
        )

        # Log the initial parameter values
        color = self.get_parameter('display_color').get_parameter_value().string_value
        prefix = self.get_parameter('message_prefix').get_parameter_value().string_value
        detailed = self.get_parameter('detailed_logging').get_parameter_value().bool_value

        self.get_logger().info(f"Parameters initialized:")
        self.get_logger().info(f"  display_color: {color}")
        self.get_logger().info(f"  message_prefix: {prefix}")
        self.get_logger().info(f"  detailed_logging: {detailed}")

    def setup_node(self) -> None:
        """
        Setup the subscriber.

        Demonstrates:
        - ROS2 subscriber creation
        - Callback function binding
        - Topic naming conventions
        """
        # Create subscriber for String messages on 'chatter' topic
        self._subscription = self.create_subscription(
            String,
            'chatter',
            self.message_callback,
            10  # Queue size
        )

        # Prevent unused variable warning
        self._subscription

        self.get_logger().info(
            f"Subscriber node '{self.get_name()}' started"
        )
        self.get_logger().info("Subscribed to topic: /chatter")

    def get_color_code(self, color_name: str) -> str:
        """
        Get ANSI color code for terminal output.

        Args:
            color_name: Name of the color

        Returns:
            str: ANSI color code

        Demonstrates:
        - Dictionary usage for color mapping
        - String manipulation
        - Default value handling
        """
        color_codes = {
            'red': '\033[91m',
            'green': '\033[92m',
            'yellow': '\033[93m',
            'blue': '\033[94m',
            'magenta': '\033[95m',
            'cyan': '\033[96m',
            'white': '\033[97m',
            'reset': '\033[0m'
        }
        return color_codes.get(color_name.lower(), color_codes['white'])

    def format_colored_text(self, text: str, color: str) -> str:
        """
        Format text with color for terminal output.

        Args:
            text: Text to format
            color: Color name

        Returns:
            str: Formatted text with color codes

        Demonstrates:
        - String formatting with color codes
        - Method composition
        """
        color_code = self.get_color_code(color)
        reset_code = self.get_color_code('reset')
        return f"{color_code}{text}{reset_code}"

    def message_callback(self, msg: String) -> None:
        """
        Callback function called when a message is received.

        Args:
            msg: The received String message

        Demonstrates:
        - Callback function implementation
        - Message handling and processing
        - Type hints for message parameters
        - ROS2 parameter usage
        - Colored terminal output
        """
        # Increment message counter
        self._message_count += 1

        # Get current parameter values
        color = self.get_parameter('display_color').get_parameter_value().string_value
        prefix = self.get_parameter('message_prefix').get_parameter_value().string_value
        detailed = self.get_parameter('detailed_logging').get_parameter_value().bool_value

        # Process the received message
        received_text = msg.data

        # Format the main message with color
        main_message = f"{prefix} message #{self._message_count}: '{received_text}'"
        colored_message = self.format_colored_text(main_message, color)

        # Print colored message to console (not through logger to preserve colors)
        print(colored_message)

        # Also log normally for ROS2 logging system
        self.get_logger().info(colored_message)

        # Optional detailed logging based on parameter
        if detailed:
            word_count = len(received_text.split())
            detail_message = f"Message contains {word_count} words"
            colored_detail = self.format_colored_text(detail_message, color)
            print(f"  {colored_detail}")

    def get_message_count(self) -> int:
        """
        Get the total number of messages received.

        Returns:
            int: Total number of messages received

        Demonstrates:
        - Getter method implementation
        - Encapsulation of class attributes
        """
        return self._message_count

    def cleanup(self) -> None:
        """
        Cleanup resources before shutdown.

        Demonstrates proper resource management.
        """
        self.get_logger().info("Cleaning up subscriber node...")

        # Subscription is automatically destroyed when node is destroyed
        self._subscription = None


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
        # Create subscriber object (demonstrates object vs class)
        subscriber = SimpleSubscriber()

        # Start the node (this will block until Ctrl+C)
        rclpy.spin(subscriber)

    except KeyboardInterrupt:
        print("Keyboard interrupt received")

    except Exception as e:
        print(f"Error occurred: {e}")

    finally:
        # Cleanup and shutdown
        if 'subscriber' in locals():
            subscriber.cleanup()
            print(f"Total messages received: {subscriber.get_message_count()}")
        rclpy.shutdown()


if __name__ == '__main__':
    main()