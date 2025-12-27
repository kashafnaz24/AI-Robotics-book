---
sidebar_position: 4
---

# Foundations Quiz

Test your understanding of foundational robotics concepts with these assessment questions.

## Multiple Choice Questions

1. What does DOF stand for in robotics?
   a) Dynamic Operating Force
   b) Degrees of Freedom
   c) Digital Operating Framework
   d) Dynamic Operational Function

2. Which of the following is NOT a core component of a robot?
   a) Mechanical Structure
   b) Sensory System
   c) Control System
   d) Internet Connection

3. In the robotics pipeline, what comes after perception?
   a) Actuation
   b) Understanding
   c) Planning
   d) Control

4. What does ZMP stand for in humanoid robotics?
   a) Zero Moment Point
   b) Zero Motion Parameter
   c) Z-axis Motion Point
   d) Zero Motor Position

5. Which control approach is best for maintaining stable walking in humanoid robots?
   a) Open-loop control
   b) PID control
   c) ZMP-based control
   d) Feedforward control

## Short Answer Questions

6. Explain the difference between forward kinematics and inverse kinematics.

7. What are the main challenges in humanoid robot balance control?

8. Describe the three main components of a PID controller and their functions.

9. What is the difference between static walking and dynamic walking in humanoid robots?

10. Explain why simulation environments are important in robotics development.

## Answers

1. b) Degrees of Freedom
2. d) Internet Connection
3. b) Understanding
4. a) Zero Moment Point
5. c) ZMP-based control

6. Forward kinematics calculates the end-effector position based on joint angles, while inverse kinematics calculates the required joint angles to achieve a desired end-effector position.

7. The main challenges in humanoid robot balance control include maintaining the center of mass within the support polygon, dealing with dynamic disturbances, coordinating multiple degrees of freedom, and ensuring stability during walking and other dynamic motions.

8. The three components of a PID controller are: Proportional (P) - responds to current error; Integral (I) - eliminates steady-state error; Derivative (D) - predicts future error based on rate of change.

9. Static walking maintains static stability at all times (ZMP within support polygon), making it stable but slow. Dynamic walking allows temporary loss of static stability, similar to human walking, enabling faster and more efficient locomotion.

10. Simulation environments are important because they provide a safe, cost-effective way to test robot behaviors without risk of hardware damage, allow for rapid prototyping and iteration, enable testing of dangerous scenarios, and provide controlled environments for algorithm validation.