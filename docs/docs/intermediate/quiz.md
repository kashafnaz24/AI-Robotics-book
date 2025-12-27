---
sidebar_position: 3
---

# Intermediate Robotics Quiz

Test your understanding of intermediate robotics concepts with these assessment questions.

## Multiple Choice Questions

1. What does the Jacobian matrix represent in robotics?
   a) The relationship between joint velocities and end-effector velocities
   b) The mass distribution of the robot
   c) The stiffness of robot joints
   d) The friction coefficients of robot joints

2. Which of the following is a key advantage of computed torque control?
   a) It requires no dynamic model of the robot
   b) It linearizes and decouples the robot dynamics
   c) It only works for static positions
   d) It reduces the number of sensors needed

3. In SLAM (Simultaneous Localization and Mapping), what is being estimated simultaneously?
   a) Robot position and velocity
   b) Robot trajectory and sensor noise
   c) Robot pose and environment map
   d) Robot acceleration and joint torques

4. What is the primary purpose of a Kalman filter in robotics?
   a) To control robot actuators
   b) To plan robot trajectories
   c) To estimate robot state from noisy sensor data
   d) To generate robot motion commands

5. Which sampling-based motion planning algorithm is most commonly used?
   a) A* algorithm
   b) Dijkstra's algorithm
   c) Rapidly-exploring Random Tree (RRT)
   d) Gradient descent

## Short Answer Questions

6. Explain the difference between forward kinematics and differential kinematics.

7. What are the main challenges in dynamic walking for humanoid robots compared to static walking?

8. Describe the components of a typical robot state estimation system.

9. What is the difference between holonomic and non-holonomic constraints in robotics?

10. Explain how sensor fusion improves robot perception capabilities.

## Answers

1. a) The relationship between joint velocities and end-effector velocities
2. b) It linearizes and decouples the robot dynamics
3. c) Robot pose and environment map
4. c) To estimate robot state from noisy sensor data
5. c) Rapidly-exploring Random Tree (RRT)

6. Forward kinematics calculates end-effector position from joint angles, while differential kinematics (using the Jacobian) relates joint velocities to end-effector velocities, providing the instantaneous relationship between joint space and Cartesian space motion.

7. Dynamic walking challenges include maintaining balance during aerial phases, handling higher speeds and accelerations, managing complex center of mass trajectories, dealing with underactuation during flight phases, and recovering from disturbances more quickly than static walking.

8. A typical robot state estimation system includes: sensors (IMU, encoders, cameras, LIDAR), a mathematical model of robot dynamics, a filtering algorithm (Kalman filter, particle filter), and sensor fusion techniques to combine multiple sensor inputs into a consistent state estimate.

9. Holonomic constraints only depend on the configuration variables (positions) and not on velocities. Non-holonomic constraints explicitly involve velocities and cannot be integrated to position constraints. For example, a car cannot move sideways instantaneously (non-holonomic), while a robot on linear guides can move in all allowed directions (holonomic).

10. Sensor fusion improves robot perception by combining complementary information from multiple sensors, reducing uncertainty through redundant measurements, providing robustness against individual sensor failures, and enabling capabilities that would be impossible with a single sensor type (e.g., visual-inertial odometry).