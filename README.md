# ROS2 Tutorial: Complete Guide to ROS2 and Object-Oriented Python

A comprehensive educational workspace demonstrating ROS2 fundamentals and Object-Oriented Design (OOD) in Python through practical examples.

## Table of Contents
1. [Prerequisites & Installation](#prerequisites--installation)
2. [ROS2 Workspace Fundamentals](#ros2-workspace-fundamentals)
3. [ROS2 Packages](#ros2-packages)
4. [ROS2 Nodes](#ros2-nodes)
5. [Running Nodes](#running-nodes)
6. [Topics and Communication](#topics-and-communication)
7. [Launch Files](#launch-files)
8. [Parameters](#parameters)
9. [Logging](#logging)
10. [ROS Bags](#ros-bags)
11. [Python Inheritance](#python-inheritance)

---

## Prerequisites & Installation

### ROS2 Installation (Ubuntu 22.04)

1. **Setup sources**
   ```bash
   sudo apt install software-properties-common
   sudo add-apt-repository universe
   sudo apt update && sudo apt install curl -y
   sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
   ```

2. **Install ROS2 Humble**
   ```bash
   sudo apt update
   sudo apt install ros-humble-desktop python3-colcon-common-extensions
   ```

3. **Setup environment**
   ```bash
   echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
   source ~/.bashrc
   ```

---

## ROS2 Workspace Fundamentals

### Understanding Workspaces

A ROS2 workspace is a directory structure for organizing your ROS2 projects:

```
simple-ros2-package/           # Workspace root
├── src/                       # Source code (packages)
│   ├── simple_publisher/      # Publisher package
│   └── simple_subscriber/     # Subscriber package
├── build/                     # Build artifacts (auto-generated)
├── install/                   # Installed files (auto-generated)
└── log/                       # Build logs (auto-generated)
```

### Building Your Workspace

1. **Build the workspace**
   ```bash
   cd simple-ros2-package
   colcon build --symlink-install
   ```

   > **Note**: `--symlink-install` creates symbolic links instead of copying files, allowing real-time updates to Python scripts without rebuilding.

2. **Source the workspace**
   ```bash
   source install/setup.bash
   ```

3. **Verify installation**
   ```bash
   ros2 pkg list | grep simple
   ```

  > **Note**: `| grep xyz` filters for all lines containing `xyz` in the output.
---

## ROS2 Packages

### What is a Package?

A ROS2 package is the organizational unit for ROS2 code. Each package contains:
- **Source code** (scripts/, src/)
- **Configuration files** (package.xml, CMakeLists.txt)
- **Launch files** (launch/)
- **Dependencies** and metadata

### Package Structure

```
simple_publisher/
├── CMakeLists.txt            # Build configuration
├── package.xml               # Package metadata & dependencies
├── scripts/                  # Python executables
│   ├── publisher_node.py     # Main publisher
│   └── pose_publisher_node.py # Inherited publisher
└── launch/                   # Launch files
    ├── publisher.launch.py
    └── pose_publisher.launch.py
```

### Creating Packages

```bash
# Create a new package with dependencies
ros2 pkg create --build-type ament_cmake my_package --dependencies rclpy std_msgs

# Build your package
colcon build --packages-select my_package
```

### Package Dependencies

In `package.xml`, dependencies are declared:
```xml
<depend>rclpy</depend>          <!-- Python ROS2 library -->
<depend>std_msgs</depend>       <!-- Standard message types -->
<depend>geometry_msgs</depend>  <!-- Geometry message types -->
```

---

## ROS2 Nodes

### What is a Node?

A **node** is a single process that performs a specific task in your ROS2 system. Nodes:
- Communicate via **topics**, **services**, or **actions**
- Can **publish** data, **subscribe** to data, or both
- Run independently and can be distributed across machines

### Node Implementation Example

Our `SimplePublisher` demonstrates publishing to topics:

```python
class SimplePublisher(Node):  # Inheritance from rclpy.Node
    def __init__(self, node_name: str = "simple_publisher"):
        super().__init__(node_name)  # Call parent constructor

        # Type-hinted attributes
        self._publisher: Optional[Publisher] = None
        self._timer: Optional[Timer] = None
        self._message_count: int = 0

        self.setup_node()
```

### Node Lifecycle

1. **Initialization**: Create publishers, subscribers, timers
2. **Spinning**: Process callbacks and handle communication
3. **Cleanup**: Destroy resources before shutdown

---

## Running Nodes

### Basic Node Execution

```bash
# Run a single node
ros2 run simple_publisher publisher_node.py

# Run in another terminal
ros2 run simple_subscriber subscriber_node.py
```

### Node Management Commands

```bash
# List running nodes
ros2 node list

# Get node information
ros2 node info /simple_publisher_node

# Kill a specific node
ros2 lifecycle set /node_name shutdown
```

### Setting Parameters at Runtime

```bash
# Run node with parameters
ros2 run simple_subscriber subscriber_node.py --ros-args -p display_color:=red -p message_prefix:=HEARD
```

---

## Topics and Communication

### Understanding Topics

**Topics** are named channels for asynchronous communication between nodes:
- **Publishers** send messages to topics
- **Subscribers** receive messages from topics
- **Many-to-many** communication pattern

### Topic Commands

```bash
# List all active topics
ros2 topic list

# See topic information
ros2 topic info /chatter

# Monitor topic messages
ros2 topic echo /chatter

# Publish manually to a topic
ros2 topic pub /chatter std_msgs/msg/String "data: 'Hello from command line'"

# See message rate
ros2 topic hz /chatter

# Show topic type
ros2 topic type /chatter
```

### Message Types

Our examples use two message types:

1. **std_msgs/String**: Simple text messages
   ```python
   from std_msgs.msg import String
   msg = String()
   msg.data = "Hello World!"
   ```

2. **geometry_msgs/Twist**: Robot velocity commands
   ```python
   from geometry_msgs.msg import Twist
   twist = Twist()
   twist.linear.x = 1.0    # Forward speed
   twist.angular.z = 0.5   # Turning speed
   ```

---

## Launch Files

### What are Launch Files?

Launch files allow you to:
- **Start multiple nodes** simultaneously
- **Set parameters** for nodes
- **Configure remappings** between topics
- **Organize complex system startup**

### Basic Launch File Structure

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='simple_publisher',
            executable='publisher_node.py',
            name='my_publisher',
            output='screen',
            parameters=[
                {'param_name': 'param_value'}
            ],
            remappings=[
                ('/old_topic', '/new_topic')
            ]
        )
    ])
```

### Running Launch Files

```bash
# Launch a specific file
ros2 launch simple_publisher publisher.launch.py

# Launch multiple nodes
ros2 launch simple_subscriber subscriber.launch.py

# See available launch files
ros2 launch simple_publisher <TAB><TAB>
```

### Advanced Launch Examples

```bash
# Launch both publisher and subscriber together
ros2 launch simple_publisher publisher.launch.py &
ros2 launch simple_subscriber subscriber.launch.py
```

---

## Parameters

### Understanding Parameters

**Parameters** are configuration values that can be:
- Set at **node startup**
- Changed at **runtime**
- Configured via **launch files** or **command line**

### Parameter Types

Our subscriber demonstrates three parameter types:
- **String**: `display_color` (red, green, blue, yellow, cyan, magenta, white)
- **String**: `message_prefix` (custom text prefix)
- **Boolean**: `detailed_logging` (enable/disable extra info)

### Parameter Commands

```bash
# List all parameters for a node
ros2 param list /simple_subscriber_node

# Get parameter value
ros2 param get /simple_subscriber_node display_color

# Set parameter value (runtime)
ros2 param set /simple_subscriber_node display_color blue

# Dump all parameters to file
ros2 param dump /simple_subscriber_node > my_params.yaml

# Load parameters from file
ros2 param load /simple_subscriber_node my_params.yaml
```

### Parameter Usage in Code

```python
# Declare parameter with default
self.declare_parameter('display_color', 'white')

# Get current parameter value
color = self.get_parameter('display_color').get_parameter_value().string_value

# Use parameter in callback
colored_message = self.format_colored_text(message, color)
```

---

## Logging

### ROS2 Logging Levels

ROS2 provides structured logging with different severity levels:

```python
self.get_logger().debug("Detailed debugging information")
self.get_logger().info("General information")
self.get_logger().warn("Warning message")
self.get_logger().error("Error occurred")
self.get_logger().fatal("Critical error")
```

### Logging Commands

```bash
# Set logging level for a specific node
ros2 run simple_publisher publisher_node.py --ros-args --log-level debug

# Set logging level for all nodes
export RCUTILS_LOGGING_SEVERITY=DEBUG
```

### Colored Console Output

Our subscriber also demonstrates custom colored output:
```python
def format_colored_text(self, text: str, color: str) -> str:
    color_codes = {
        'red': '\033[91m', 'green': '\033[92m', 'blue': '\033[94m'
    }
    return f"{color_codes[color]}{text}\033[0m"
```

---

## ROS Bags

### What are ROS Bags?

**ROS Bags** record and replay ROS2 topic data, useful for:
- **Testing** algorithms with recorded data
- **Debugging** system behavior
- **Sharing** datasets between developers
- **Offline analysis** of robot behavior

### Recording Data

```bash
# Record all topics
ros2 bag record -a

# Record specific topics
ros2 bag record /chatter /cmd_vel

# Record with custom name
ros2 bag record -o my_experiment /chatter

# Record for specific duration
ros2 bag record --duration 30 /chatter
```

### Playing Back Data

```bash
# List available bags
ls *.bag/

# Play back recorded data
ros2 bag play my_experiment

# Play at different speed
ros2 bag play -r 2.0 my_experiment  # 2x speed

# Play in loop
ros2 bag play -l my_experiment

# Play specific topics only
ros2 bag play my_experiment --topics /chatter
```

### Bag Information

```bash
# Get bag information
ros2 bag info my_experiment

# Example output shows:
# - Duration
# - Number of messages
# - Topics recorded
# - Message types
```

### Practical Bag Workflow

1. **Start your nodes**:
   ```bash
   ros2 run simple_publisher publisher_node.py
   ```

2. **Record data**:
   ```bash
   ros2 bag record /chatter
   ```

3. **Stop recording** (Ctrl+C after some time)

4. **Stop the publisher** and **replay the data**:
   ```bash
   ros2 bag play <bag_name>
   ```

5. **Start subscriber** to see replayed messages:
   ```bash
   ros2 run simple_subscriber subscriber_node.py
   ```

---

## Python Inheritance

### Object-Oriented Design Concepts

This tutorial demonstrates key OOD principles:

#### 1. **Basic Inheritance**
```python
class SimplePublisher(Node):  # Inherits from rclpy.Node
    def __init__(self, node_name: str = "simple_publisher"):
        super().__init__(node_name)  # Call parent constructor
```

#### 2. **Method Overriding**
```python
class VelocityPublisher(SimplePublisher):  # Inherits from SimplePublisher
    def setup_node(self) -> None:
        super().setup_node()  # Call parent method first
        # Add additional functionality
        self._twist_publisher = self.create_publisher(Twist, 'cmd_vel', 10)
```

#### 3. **Type Hints**
```python
from typing import Optional
from rclpy.publisher import Publisher

class SimplePublisher(Node):
    def __init__(self, node_name: str = "simple_publisher") -> None:
        self._publisher: Optional[Publisher] = None
        self._message_count: int = 0
```

#### 4. **Encapsulation**
```python
class SimpleSubscriber(Node):
    def __init__(self):
        self._message_count: int = 0  # Private attribute

    def get_message_count(self) -> int:  # Public getter method
        return self._message_count
```

### Inheritance Hierarchy

```
Node (rclpy.Node)
└── SimplePublisher
    └── VelocityPublisher  # Extends SimplePublisher
```

### Benefits of Inheritance

1. **Code Reuse**: VelocityPublisher reuses all SimplePublisher functionality
2. **Extension**: Adds velocity publishing while keeping string publishing
3. **Polymorphism**: Both can be used as Node objects
4. **Maintainability**: Changes to SimplePublisher affect VelocityPublisher

---

## Practical Exercises

### Exercise 1: Basic Pub/Sub
1. Run the publisher: `ros2 run simple_publisher publisher_node.py`
2. In another terminal, run the subscriber: `ros2 run simple_subscriber subscriber_node.py`
3. Observe the communication on `/chatter` topic
4. Use `ros2 topic echo /chatter` to monitor messages

### Exercise 2: Parameter Experimentation
1. Run subscriber with different colors:
   ```bash
   ros2 run simple_subscriber subscriber_node.py --ros-args -p display_color:=red
   ```
2. Change parameters at runtime:
   ```bash
   ros2 param set /simple_subscriber_node display_color blue
   ```
3. Try different prefixes and enable/disable detailed logging

### Exercise 3: Launch Files
1. Use launch files to start nodes:
   ```bash
   ros2 launch simple_publisher publisher.launch.py
   ros2 launch simple_subscriber subscriber.launch.py
   ```
2. Modify launch files to change default parameters

### Exercise 4: ROS Bags
1. Record data: `ros2 bag record /chatter /cmd_vel`
2. Stop all nodes
3. Replay data: `ros2 bag play <bag_name>`
4. Start subscriber to see replayed messages

### Exercise 5: Inheritance
1. Run the base publisher: `ros2 run simple_publisher publisher_node.py`
2. Run the inherited velocity publisher: `ros2 run simple_publisher pose_publisher_node.py`
3. Compare outputs - notice how VelocityPublisher extends functionality
4. Monitor both topics: `ros2 topic echo /chatter` and `ros2 topic echo /cmd_vel`

### Exercise 6: System Integration
1. Start all nodes using launch files
2. Monitor all topics and parameters
3. Record a complete session with ROS bags
4. Analyze the recorded data

---

## Common Commands Reference

```bash
# Workspace commands
colcon build --symlink-install
source install/setup.bash

# Node commands
ros2 run <package> <executable>
ros2 node list
ros2 node info <node_name>

# Topic commands
ros2 topic list
ros2 topic echo <topic_name>
ros2 topic pub <topic_name> <msg_type> <msg_data>
ros2 topic hz <topic_name>

# Parameter commands
ros2 param list <node_name>
ros2 param get <node_name> <param_name>
ros2 param set <node_name> <param_name> <value>

# Launch commands
ros2 launch <package> <launch_file>

# Bag commands
ros2 bag record <topics>
ros2 bag play <bag_name>
ros2 bag info <bag_name>

# Package commands
ros2 pkg list
ros2 pkg create <package_name>
```

---

## Troubleshooting

### Common Issues

1. **"Package not found"**: Make sure you've sourced the workspace with `source install/setup.bash`
2. **"No executable found"**: Check that scripts are executable with `chmod +x script.py`
3. **Python path issues**: Use `/usr/bin/python3` instead of `/usr/bin/env python3` if using anaconda
4. **Build failures**: Run `colcon build --symlink-install` and check for missing dependencies

### Debug Commands

```bash
# Check ROS2 environment
printenv | grep ROS

# Verify package installation
ros2 pkg list | grep simple

# Check node execution
ros2 run simple_publisher publisher_node.py --ros-args --log-level debug
```

This comprehensive tutorial covers all essential ROS2 concepts through practical, hands-on examples that demonstrate both ROS2 functionality and Python object-oriented programming principles.
