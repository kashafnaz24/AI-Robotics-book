---
sidebar_position: 1
---

# ROS 2 Basics

This section introduces the Robot Operating System 2 (ROS 2), a flexible framework for writing robot software. ROS 2 is an evolution of the original ROS, designed to be more robust, scalable, and suitable for production environments.

## Overview

ROS 2 provides libraries and tools to help software developers create robot applications. It provides hardware abstraction, device drivers, libraries, visualizers, message-passing, package management, and more.

## Key Concepts

### Nodes
A node is a process that performs computation. ROS 2 is designed to be a system of multiple nodes that work together to perform complex robotics tasks. Each node is designed to perform a specific task and communicate with other nodes through messages.

### Packages
Packages are the software organization unit of ROS 2 code. Each package can contain libraries, executables, configuration files, and other resources required for the functionality it provides.

### Topics and Messages
Topics are named buses over which nodes exchange messages. Messages are the data packets sent from publishers to subscribers on a topic. ROS 2 uses a publish-subscribe communication pattern for asynchronous message passing.

### Services
Services provide a request-response communication pattern. A service client sends a request to a service server, which processes the request and returns a response.

### Actions
Actions are a more advanced communication pattern that allows for long-running tasks with feedback and the ability to cancel the task before completion.

## ROS 2 Architecture

ROS 2 uses a DDS (Data Distribution Service) implementation for communication between nodes. This provides:

- **Decentralized communication**: No central master node required
- **Language independence**: Support for multiple programming languages
- **Real-time support**: Deterministic communication for time-critical applications
- **Security**: Built-in security features for safe deployment

## Getting Started with ROS 2

### Installation
ROS 2 can be installed on various platforms including Ubuntu, Windows, and macOS. The current recommended distribution is Humble Hawksbill (ROS 2), which provides long-term support.

### Basic Commands
- `ros2 run <package_name> <executable_name>`: Run a node
- `ros2 launch <package_name> <launch_file>`: Launch multiple nodes at once
- `ros2 topic list`: List available topics
- `ros2 service list`: List available services
- `ros2 node list`: List active nodes

## ROS 2 for Humanoid Robotics

ROS 2 is particularly well-suited for humanoid robotics due to:

- **Standardized interfaces**: Common message types for sensors and actuators
- **Robot description format (URDF)**: Standard way to describe robot kinematics
- **Navigation stack**: Tools for path planning and obstacle avoidance
- **Control frameworks**: ros2_control for hardware abstraction and control
- **Simulation integration**: Seamless integration with Gazebo and other simulators

## Next Steps

In the following sections, we'll explore specific ROS 2 concepts relevant to humanoid robotics, including:
- Working with robot descriptions and URDF
- Implementing controllers with ros2_control
- Using navigation and planning tools
- Integrating with perception systems