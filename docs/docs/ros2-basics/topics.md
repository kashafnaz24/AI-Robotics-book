---
sidebar_position: 3
---

# ROS 2 Topics

Topics are named buses over which nodes exchange messages in a publish-subscribe communication pattern. Understanding topics is crucial for designing distributed robotic systems with ROS 2.

## Understanding Topics

### What are Topics?

Topics are named channels through which ROS 2 nodes communicate using the publish-subscribe pattern. Publishers send messages to topics, and subscribers receive messages from topics. This enables asynchronous, decoupled communication between nodes.

### Topic Characteristics

- **Anonymous**: Publishers and subscribers don't need to know about each other
- **Broadcast**: Messages go to all subscribers on a topic
- **Asynchronous**: Publishers and subscribers can run at different rates
- **Typed**: Each topic has a specific message type

## Topic Communication Pattern

### Publish-Subscribe Model

The publish-subscribe model works as follows:
1. Publishers send messages to a topic
2. The ROS 2 middleware routes messages to all subscribers
3. Subscribers receive messages asynchronously
4. Multiple publishers can send to the same topic
5. Multiple subscribers can listen to the same topic

### Message Flow

```
Publisher Node 1 →
                   → Topic → Subscriber Node 1
Publisher Node 2 →            Subscriber Node 2
                              Subscriber Node 3
```

## Quality of Service (QoS)

QoS settings define how messages are delivered:

### Reliability
- **Reliable**: All messages are delivered (with retries)
- **Best Effort**: Messages may be lost (faster, no retries)

### Durability
- **Transient Local**: Late-joining subscribers receive last message
- **Volatile**: No messages stored for late joiners

### History
- **Keep Last**: Store N most recent messages
- **Keep All**: Store all messages (use carefully)

### Depth
Number of messages to store in the queue for each publisher/subscriber pair.

## Working with Topics

### Creating Publishers

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):
    def __init__(self):
        super().__init__('publisher_node')

        # Create publisher with QoS profile
        self.publisher = self.create_publisher(
            String,
            'topic_name',
            10  # queue size
        )

        # Create timer to publish periodically
        self.timer = self.create_timer(0.5, self.publish_message)
        self.counter = 0

    def publish_message(self):
        msg = String()
        msg.data = f'Hello World: {self.counter}'
        self.publisher.publish(msg)
        self.counter += 1
```

### Creating Subscribers

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
    def __init__(self):
        super().__init__('subscriber_node')

        # Create subscriber with QoS profile
        self.subscription = self.create_subscription(
            String,
            'topic_name',
            self.listener_callback,
            10  # queue size
        )
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: {msg.data}')
```

## Common Message Types

### Standard Messages

ROS 2 provides many standard message types:
- `std_msgs`: Basic data types (String, Int32, Float64, etc.)
- `geometry_msgs`: Geometric primitives (Point, Pose, Twist, etc.)
- `sensor_msgs`: Sensor data (LaserScan, Image, JointState, etc.)
- `nav_msgs`: Navigation-related messages (Odometry, Path, etc.)

### Custom Messages

You can create custom message types:
1. Define the message in a `.msg` file
2. Add message definition to `CMakeLists.txt`
3. Build the package to generate message code
4. Use the custom message type in your nodes

## Topic Tools

### Command Line Tools

ROS 2 provides command-line tools for topic inspection:

```bash
# List all topics
ros2 topic list

# Show topic type
ros2 topic type <topic_name>

# Echo topic messages
ros2 topic echo <topic_name> <message_type>

# Publish to a topic
ros2 topic pub <topic_name> <message_type> <values>

# Show topic info
ros2 topic info <topic_name>
```

## Best Practices

### Topic Naming

- Use descriptive, consistent names
- Follow naming conventions (lowercase, underscores)
- Group related topics with prefixes (e.g., `/arm/joint_states`, `/arm/commands`)
- Avoid reserved names and special characters

### Message Design

- Keep messages small and efficient
- Use appropriate data types
- Consider message frequency and bandwidth
- Design for future extensibility

### QoS Selection

- Choose reliability based on application needs
- Consider durability for state-like topics
- Match QoS settings between publishers and subscribers
- Test with realistic network conditions

## Advanced Topic Concepts

### Topic Remapping

Topics can be remapped at runtime:
- Using launch file parameters
- Command-line arguments
- Environment variables

### Latching

Latching ensures new subscribers receive the last published message:
- Useful for state topics
- Implemented through transient local durability
- Avoids waiting for next message

### Throttling

Control message rate for high-frequency topics:
- Use message filters
- Implement custom throttling logic
- Consider computational load

## Troubleshooting Common Issues

### Topic Connection Problems

If nodes can't communicate via topics:
- Check topic names for typos
- Verify message types match
- Confirm QoS settings are compatible
- Use `ros2 topic list` to verify topics exist
- Check network configuration for multi-machine setups

### Performance Issues

For high-frequency or large messages:
- Optimize message size
- Adjust QoS settings appropriately
- Consider message compression
- Profile network and CPU usage

### Memory Issues

With high-frequency topics:
- Reduce queue sizes appropriately
- Monitor memory usage
- Consider message lifespan
- Implement message cleanup

Topics form the backbone of ROS 2 communication and proper understanding of their use is essential for creating distributed robotic applications. The publish-subscribe pattern enables scalable, decoupled systems that can grow from simple single-robot applications to complex multi-robot systems.