---
sidebar_position: 3
---

# Chapter 3: Control Theory for Robotics

## Table of Contents
- 3.1 Introduction to Control Theory
- 3.2 Basic Control Concepts
- 3.3 Classical Control Techniques
- 3.4 Modern Control Methods
- 3.5 Control for Robotic Systems
- 3.6 Advanced Control Strategies
- 3.7 Implementation Considerations
- 3.8 Control for Humanoid Robots
- 3.9 Chapter Summary
- 3.10 Exercises

## 3.1 Introduction to Control Theory

Control theory is the mathematical foundation for making robots behave as intended. It provides the essential tools to design systems that can maintain stability, follow trajectories, and respond appropriately to disturbances. This chapter introduces the fundamental concepts and techniques that form the basis of robotic control systems.

Robotic control systems must address several challenges that distinguish them from simpler control problems:
- **Nonlinear dynamics**: Robot systems are inherently nonlinear
- **Multi-input, multi-output systems**: Multiple actuators control complex movements
- **Constraints**: Physical limits on joint angles, velocities, and torques
- **Uncertainty**: Model inaccuracies and environmental disturbances

## 3.2 Basic Control Concepts

### 3.2.1 Open-Loop vs. Closed-Loop Control

**Open-loop control** sends commands to a system without measuring its response. While simple to implement, open-loop control cannot correct for errors or disturbances, making it suitable only for well-characterized systems with minimal external influences.

**Closed-loop (feedback) control** measures the system's output and adjusts the input accordingly. This feedback mechanism enables robust performance in the presence of disturbances and model uncertainties, making it the foundation of most practical robotic control systems.

### 3.2.2 System Response Characteristics

Key characteristics of control system performance include:
- **Stability**: The system returns to equilibrium after disturbances
- **Accuracy**: How closely the output follows the desired reference
- **Speed of response**: How quickly the system reaches the desired state
- **Robustness**: Performance in the presence of uncertainties and disturbances

### 3.2.3 Control System Architecture

A typical feedback control system includes:
1. **Reference input**: The desired system behavior
2. **Controller**: Computes control actions based on error
3. **Plant**: The system being controlled (robot)
4. **Sensor**: Measures system output
5. **Feedback path**: Connects sensor output to controller

## 3.3 Classical Control Techniques

### 3.3.1 PID Control

The Proportional-Integral-Derivative (PID) controller is the most widely used control approach in robotics due to its simplicity and effectiveness:

- **Proportional (P)**: Responds to current error with immediate corrective action
- **Integral (I)**: Accumulates past errors to eliminate steady-state error
- **Derivative (D)**: Predicts future error based on rate of change to reduce overshoot

The PID control law is: `u(t) = Kp*e(t) + Ki*∫e(t)dt + Kd*de(t)/dt`

Where `u(t)` is the control signal and `e(t)` is the error between desired and actual values.

**Tuning PID controllers** requires balancing three competing objectives:
- Response speed (proportional term)
- Elimination of steady-state error (integral term)
- Stability and overshoot reduction (derivative term)

### 3.3.2 Frequency Domain Analysis

Frequency domain techniques analyze system behavior in terms of frequency response:
- **Bode plots**: Show magnitude and phase response across frequencies
- **Nyquist plots**: Graphical method for stability analysis
- **Gain and phase margins**: Measures of relative stability

## 3.4 Modern Control Methods

### 3.4.1 State-Space Representation

State-space representation provides a more general framework for control system analysis:
```
x_dot = Ax + Bu
y = Cx + Du
```
Where x is the state vector, u is the input vector, and y is the output vector.

State-space methods enable:
- Analysis of multi-input, multi-output (MIMO) systems
- Optimal control design
- Advanced control techniques like LQR and Kalman filtering

### 3.4.2 Linear Quadratic Regulator (LQR)

LQR is an optimal control technique that minimizes a quadratic cost function:
```
J = ∫[x'(t)Qx(t) + u'(t)Ru(t)]dt
```
Where Q penalizes state errors and R penalizes control effort.

LQR provides optimal control gains that balance performance and control effort, making it valuable for robotic applications.

## 3.5 Control for Robotic Systems

### 3.5.1 Joint Space Control

Joint space control operates in the robot's joint coordinate system:
- Each joint is controlled independently
- Effective for simple point-to-point motions
- Computationally efficient
- Does not account for interactions between joints in task space

### 3.5.2 Operational Space Control

Operational space control directly controls the end-effector position and orientation in Cartesian space:
- More intuitive for task execution
- Requires knowledge of robot kinematics
- Accounts for dynamic coupling between joints
- Enables decoupled control of different task directions

The operational space control law is:
```
τ = J'(x_d - λ(x - x_d)) + g(q)
```
Where J is the Jacobian matrix and λ is the stiffness matrix.

### 3.5.3 Impedance Control

Impedance control regulates the relationship between force and position, allowing robots to behave like springs, dampers, or masses:
```
M_d(x_d - x) + B_d(x_d_dot - x_dot) + K_d(x_d - x) = F_ext
```
Where M_d, B_d, and K_d are desired mass, damping, and stiffness matrices.

This approach is crucial for safe human-robot interaction and compliant manipulation tasks.

## 3.6 Advanced Control Strategies

### 3.6.1 Adaptive Control

Adaptive controllers adjust their parameters in real-time to compensate for unknown or changing system dynamics. This is particularly valuable when robot parameters (like payload) change during operation.

**Model Reference Adaptive Control (MRAC)** adjusts controller parameters to match a reference model.

**Self-Tuning Regulators (STR)** estimate system parameters online and adjust controller gains accordingly.

### 3.6.2 Robust Control

Robust controllers maintain performance despite model uncertainties and disturbances. They explicitly account for worst-case scenarios during design:

**H-infinity control** minimizes the worst-case amplification of disturbances.

**μ-synthesis** handles structured uncertainties in the system model.

### 3.6.3 Nonlinear Control

Nonlinear control techniques exploit the inherent nonlinearities in robotic systems:

**Feedback Linearization** transforms nonlinear systems into linear ones through feedback.

**Sliding Mode Control** forces the system to follow a predefined sliding surface, providing robustness to uncertainties.

## 3.7 Implementation Considerations

### 3.7.1 Discrete-Time Implementation

Real control systems operate in discrete time, requiring careful consideration:
- **Sampling rate**: Must be fast enough to capture system dynamics
- **Discretization**: Converting continuous controllers to discrete equivalents
- **Aliasing**: Preventing high-frequency signals from appearing as low-frequency noise

### 3.7.2 Actuator Constraints

Real actuators have physical limitations that control systems must respect:
- **Torque/Force limits**: Preventing actuator saturation
- **Velocity limits**: Ensuring smooth motion profiles
- **Power constraints**: Managing energy consumption
- **Safety margins**: Operating below physical limits

### 3.7.3 Sensor Considerations

Sensor quality directly impacts control performance:
- **Noise filtering**: Reducing measurement noise while preserving signal content
- **Delay compensation**: Accounting for sensor processing and communication delays
- **Sensor fusion**: Combining multiple sensors for improved estimates
- **Calibration**: Ensuring accurate sensor measurements

## 3.8 Control for Humanoid Robots

Humanoid robots present unique control challenges due to their complex dynamics and balance requirements:

### 3.8.1 Balance Control

Maintaining balance requires continuous adjustment of the center of mass. The Zero Moment Point (ZMP) criterion is often used to ensure stability during walking:

**ZMP Definition**: The point on the ground where the net moment of the ground reaction forces is zero.

For stable walking, the ZMP must remain within the support polygon (typically the foot contact area).

### 3.8.2 Walking Control

Bipedal walking is inherently unstable, requiring active control strategies:
- **Preview control**: Using future terrain information for planning
- **Model Predictive Control (MPC)**: Optimizing over a finite horizon
- **Capture point control**: Determining where to step to stop safely

### 3.8.3 Whole-Body Control

Advanced humanoid robots use whole-body control to coordinate all degrees of freedom:
- **Task prioritization**: Balancing multiple objectives (balance, manipulation, locomotion)
- **Constraint handling**: Respecting joint limits and actuator constraints
- **Contact force control**: Managing interactions with the environment

## 3.9 Chapter Summary

This chapter has covered the essential control theory concepts that enable robots to perform their intended functions. We've explored classical techniques like PID control, modern methods like state-space control, and specialized approaches for robotic systems. Understanding these control principles is crucial for developing stable, accurate, and robust robotic systems.

## 3.10 Exercises

1. Design a PID controller for a simple single-joint robot and analyze its response to different gain values.
2. Implement a basic operational space controller for a 2-DOF planar manipulator.
3. Research and compare different control approaches for humanoid balance maintenance.

---

*Continue to Chapter 4: [ROS 2 for Distributed Robotics](../action-tutorials/intro.md)*