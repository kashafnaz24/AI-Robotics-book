---
sidebar_position: 1
---

# Chapter 4: ROS 2 for Distributed Robotics

## Table of Contents
- 4.1 Introduction to ROS 2
- 4.2 ROS 2 Architecture
- 4.3 Nodes, Topics, and Services
- 4.4 Action Systems in ROS 2
- 4.5 Building Robotic Applications
- 4.6 Integration with Simulation
- 4.7 Chapter Summary
- 4.8 Exercises

## 4.1 Introduction to ROS 2

The Robot Operating System 2 (ROS 2) is the next-generation framework for developing robotic applications. Unlike its predecessor, ROS 2 is designed from the ground up to address the challenges of modern robotics, including real-time performance, security, and deployment in production environments.

ROS 2 provides a flexible framework for writing robotic software that includes:
- A communication layer for distributed systems
- Tools for building, testing, and deploying robotic applications
- A package management system for sharing code
- Integration with simulation environments
- Support for multiple programming languages

## 4.2 ROS 2 Architecture

### 4.2.1 Middleware Layer

ROS 2 uses Data Distribution Service (DDS) as its underlying communication middleware, providing:
- **Real-time performance**: Deterministic message delivery
- **Security**: Authentication, encryption, and access control
- **Scalability**: Support for large distributed systems
- **Reliability**: Quality of Service (QoS) policies for message delivery

### 4.2.2 Client Libraries

ROS 2 supports multiple client libraries:
- **rclcpp**: C++ client library
- **rclpy**: Python client library
- **rcl**: Common interface layer
- **Other languages**: Support for Rust, Java, and others

## 4.3 Nodes, Topics, and Services

### 4.3.1 Nodes

Nodes are the fundamental building blocks of ROS 2 applications:
- **Process isolation**: Each node runs in its own process
- **Communication**: Nodes communicate through topics, services, and actions
- **Lifecycle**: Nodes can have managed lifecycles for complex systems

### 4.3.2 Topics

Topics enable asynchronous, many-to-many communication:
- **Publish-subscribe pattern**: Publishers send messages, subscribers receive them
- **Message types**: Strongly typed messages defined in .msg files
- **Quality of Service**: Configurable policies for reliability and performance

### 4.3.3 Services

Services provide synchronous, request-response communication:
- **Blocking calls**: Request-response pattern
- **Message types**: Defined in .srv files
- **Use cases**: Configuration, initialization, and one-time operations

## 4.4 Action Systems in ROS 2

Actions are a critical component of robotic systems that enable long-running tasks with feedback:

### 4.4.1 Action Definition

Actions are defined with three message types:
- **Goal**: The desired action to perform
- **Result**: The outcome of the action
- **Feedback**: Intermediate status during execution

### 4.4.2 Action Server and Client

**Action Server**: Implements the action execution logic and sends feedback.

**Action Client**: Sends goals to the server and receives results and feedback.

### 4.4.3 Action Use Cases

Action systems are essential for:
- **Motion planning**: Planning and executing complex trajectories
- **Navigation**: Autonomous navigation with continuous feedback
- **Manipulation**: Grasping and manipulation tasks
- **Calibration**: Long-running system calibration procedures

## 4.5 Building Robotic Applications

### 4.5.1 Package Structure

ROS 2 packages follow a standardized structure:
```
my_robot_package/
├── CMakeLists.txt          # Build configuration for C++
├── package.xml            # Package metadata
├── src/                   # Source code
├── include/               # Header files
├── launch/                # Launch files
├── config/                # Configuration files
└── test/                  # Test files
```

### 4.5.2 Build System

ROS 2 uses Colcon as its build system:
- **colcon build**: Compiles all packages in the workspace
- **colcon test**: Runs package tests
- **ament_cmake**: CMake-based build system for C++
- **ament_python**: Python package build system

## 4.6 Integration with Simulation

ROS 2 seamlessly integrates with simulation environments:
- **Gazebo**: Physics-based simulation with ROS 2 interfaces
- **RViz2**: 3D visualization for ROS 2
- **rosbag2**: Data recording and playback
- **Gazebo ROS packages**: Plugins for ROS 2 integration

## 4.7 Chapter Summary

This chapter introduced ROS 2, the essential framework for modern distributed robotics. We've covered the architecture, communication patterns, and key concepts needed to build complex robotic applications. ROS 2 provides the foundation for integrating the various components of robotic systems and enables the development of sophisticated AI robotics applications.

## 4.8 Exercises

1. Create a simple ROS 2 package with a publisher and subscriber.
2. Implement an action server for a basic robotic task.
3. Build a launch file that starts multiple nodes for a simple robot.

---

*Continue to Chapter 5: [Gazebo Simulation for Robotics](../../gazebo-sim/intro.md)*