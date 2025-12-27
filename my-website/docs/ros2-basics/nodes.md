---
sidebar_position: 2
---

# ROS 2 Nodes

Nodes are the fundamental building blocks of ROS 2 applications. A node is a process that performs computation and communicates with other nodes through messages, services, and actions.

## Understanding Nodes

### What is a Node?

A node is an executable that uses ROS 2 client libraries to communicate with other nodes. Nodes can:
- Publish data to topics
- Subscribe to topics to receive data
- Provide services
- Call services
- Send and receive actions

### Node Architecture

In ROS 2, nodes communicate through a distributed architecture without requiring a central master. Each node discovers other nodes through the DDS (Data Distribution Service) implementation, enabling decentralized communication.

## Creating Nodes

### Node Structure

A basic ROS 2 node includes:
- A class that inherits from `rclcpp::Node` (C++) or `rclpy.Node` (Python)
- Initialization of the node with a name
- Declaration and use of parameters
- Creation of publishers, subscribers, services, or clients
- Implementation of callback functions

### Example Node Components

```python
import rclpy
from rclpy.node import Node

class MyRobotNode(Node):
    def __init__(self):
        super().__init__('my_robot_node')

        # Create publishers and subscribers
        self.publisher = self.create_publisher(String, 'topic_name', 10)
        self.subscriber = self.create_subscription(String, 'topic_name', self.callback, 10)

        # Create services and clients
        self.service = self.create_service(MyService, 'service_name', self.service_callback)

        # Set up timers
        self.timer = self.create_timer(0.1, self.timer_callback)

    def callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')
```

## Node Communication Patterns

### Publishers and Subscribers

The publish-subscribe pattern enables asynchronous communication:
- Publishers send messages to topics
- Subscribers receive messages from topics
- Multiple publishers and subscribers can use the same topic
- Messages are distributed to all subscribers

### Services and Clients

The request-response pattern enables synchronous communication:
- Services receive requests and send responses
- Clients send requests and wait for responses
- Only one service should be available for each service name
- Useful for operations that require a response

### Actions

The action pattern enables asynchronous long-running tasks:
- Actions have goals, feedback, and results
- Clients can send goals and receive feedback
- Servers execute goals and provide feedback
- Clients can cancel goals before completion

## Node Management

### Launch Files

Launch files allow starting multiple nodes at once:

```xml
<launch>
  <node pkg="my_package" exec="node_name" name="my_node">
    <param name="param_name" value="param_value"/>
  </node>
</launch>
```

### Parameters

Nodes can be configured with parameters:
- Parameters can be set at launch time
- Parameters can be changed during runtime
- Parameter files can store common configurations
- Parameter declarations define expected parameters

### Logging

Nodes should use ROS 2's logging system:
- Different log levels (debug, info, warn, error, fatal)
- Log messages are automatically timestamped
- Logs can be filtered by level and node
- Logging is thread-safe

## Best Practices

### Node Design

- Keep nodes focused on a single responsibility
- Use meaningful node and topic names
- Handle errors gracefully
- Implement proper cleanup in destructors
- Use composition for complex behaviors

### Communication

- Choose appropriate QoS (Quality of Service) profiles
- Use appropriate message types for data
- Consider message frequency and size
- Implement proper synchronization when needed

### Performance

- Minimize unnecessary message publishing
- Use efficient data structures
- Consider message serialization overhead
- Profile node performance under load

## Node Lifecycle

ROS 2 nodes have a well-defined lifecycle:
- Unconfigured: Node created but not configured
- Inactive: Node configured but not active
- Active: Node is running and processing data
- Finalized: Node is shutting down

The lifecycle manager can control the state transitions of nodes, enabling complex system startup and shutdown procedures.

## Troubleshooting Common Issues

### Node Discovery

If nodes cannot communicate:
- Check that ROS_DOMAIN_ID is the same
- Verify network configuration for multi-machine setups
- Use `ros2 node list` to verify nodes are running
- Check topic and service names for typos

### Performance Issues

If nodes are slow or unresponsive:
- Check for blocking operations in callbacks
- Verify appropriate timer periods
- Monitor CPU and memory usage
- Consider threading for intensive operations

Nodes form the foundation of ROS 2 applications and proper understanding of their creation, communication, and management is essential for building robust robotic systems.