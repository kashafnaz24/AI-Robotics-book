---
sidebar_position: 2
---

# Unity Physics Simulation

Unity's physics engine provides realistic simulation capabilities for robotics applications. Understanding how to configure and work with Unity's physics system is essential for creating accurate and stable robotic simulations.

## Physics Engine Fundamentals

### PhysX Integration

Unity uses NVIDIA PhysX for its physics simulation:
- Robust rigid body dynamics
- Advanced collision detection
- Joint constraints and articulation
- Vehicle dynamics support
- Cloth and fluid simulation capabilities

### Physics Properties

Key physics settings that affect simulation quality:
- **Fixed Timestep**: Controls physics update rate
- **Maximum Allowed Timestep**: Prevents instability during lag
- **Solver Iterations**: Accuracy of constraint solving
- **Solver Velocity Iterations**: Accuracy for velocity constraints

## Physics Configuration

### Project-Wide Physics Settings

Physics settings are configured in Edit → Project Settings → Physics:

```
- Fixed Timestep: 0.02 (50 Hz) for typical robotics
- Maximum Allowed Timestep: 0.333 (for stability)
- Solver Iteration Count: 6-10 for accuracy
- Solver Velocity Iteration Count: 1-3 for contact accuracy
```

### Script-Based Configuration

Physics settings can also be adjusted programmatically:

```csharp
using UnityEngine;

public class PhysicsConfig : MonoBehaviour
{
    void Start()
    {
        // Configure physics settings
        Time.fixedDeltaTime = 0.01f; // 100 Hz physics update
        Physics.defaultSolverIterations = 8;
        Physics.defaultSolverVelocityIterations = 3;
    }
}
```

## Collision Detection

### Collider Components

Unity provides various collider types for different needs:
- **Box Collider**: Simple rectangular collisions
- **Sphere Collider**: Spherical collision volumes
- **Capsule Collider**: Common for character/robot bodies
- **Mesh Collider**: Precise collision based on mesh geometry
- **Wheel Collider**: Specialized for vehicle wheels

### Collision Matrix

Configure which layers can collide with each other:
- Use layer-based collision filtering
- Optimize performance by disabling unnecessary collisions
- Separate robot parts from environment if needed

## Robot Physics Setup

### Rigid Body Components

Each robot link should have a Rigidbody component:

```csharp
using UnityEngine;

public class RobotLink : MonoBehaviour
{
    public float mass = 1.0f;
    public bool useGravity = true;
    public bool isKinematic = false;

    void Start()
    {
        Rigidbody rb = GetComponent<Rigidbody>();
        rb.mass = mass;
        rb.useGravity = useGravity;
        rb.isKinematic = isKinematic;
    }
}
```

### Joint Components

Connect robot links using appropriate joint types:
- **Fixed Joint**: Rigid connection
- **Hinge Joint**: Single-axis rotation
- **Configurable Joint**: Custom constraints
- **Spring Joint**: Elastic connection

### Hinge Joint Configuration

For rotational joints like robot arms:

```csharp
using UnityEngine;

public class RobotJoint : MonoBehaviour
{
    public float minAngle = -90f;
    public float maxAngle = 90f;
    public float motorForce = 10f;

    void Start()
    {
        HingeJoint hinge = GetComponent<HingeJoint>();

        JointLimits limits = new JointLimits();
        limits.min = minAngle;
        limits.max = maxAngle;
        hinge.limits = limits;

        JointMotor motor = new JointMotor();
        motor.force = motorForce;
        motor.freeSpin = false;
        hinge.motor = motor;
        hinge.useMotor = true;
    }
}
```

## Advanced Physics Features

### Articulation Bodies

For complex robotic systems, Unity provides ArticulationBody:

```csharp
using UnityEngine;

[RequireComponent(typeof(ArticulationBody))]
public class ArticulatedRobot : MonoBehaviour
{
    void ConfigureJoint(ArticulationBody body)
    {
        ArticulationDrive drive = body.xDrive;
        drive.forceLimit = 100f;
        drive.damping = 10f;
        drive.stiffness = 100f;
        body.xDrive = drive;
    }
}
```

### Collision Events

Detect and respond to collisions:

```csharp
using UnityEngine;

public class CollisionHandler : MonoBehaviour
{
    void OnCollisionEnter(Collision collision)
    {
        foreach (ContactPoint contact in collision.contacts)
        {
            Debug.Log($"Collision at: {contact.point}");
            Debug.Log($"Force: {collision.relativeVelocity.magnitude}");
        }
    }
}
```

## Performance Optimization

### Physics Performance Considerations

- **Use appropriate colliders**: Simple shapes over mesh colliders when possible
- **Optimize rigidbody count**: Combine static objects into fewer rigidbodies
- **Adjust solver iterations**: Balance accuracy with performance
- **Use Layer Collision Matrix**: Disable unnecessary collision checks

### Fixed Update vs. Update

Physics calculations should happen in FixedUpdate:
- FixedUpdate runs at fixed intervals (physics timestep)
- Update runs every frame regardless of physics
- Apply forces and torques in FixedUpdate for stability

## Robotics-Specific Physics

### Inverse Kinematics

Unity supports inverse kinematics for robot arms:

```csharp
using UnityEngine;

public class RobotArmIK : MonoBehaviour
{
    public Transform target;
    public Transform hand;
    private Animator animator;

    void Start()
    {
        animator = GetComponent<Animator>();
    }

    void OnAnimatorIK(int layer)
    {
        if (target != null)
        {
            animator.SetIKPositionWeight(AvatarIKGoal.RightHand, 1);
            animator.SetIKPosition(AvatarIKGoal.RightHand, target.position);
        }
    }
}
```

### Sensor Simulation

Simulate various robot sensors using physics:
- **Raycasting**: For distance sensors and LIDAR
- **Trigger volumes**: For proximity detection
- **Force sensors**: Through collision detection

## Troubleshooting Physics Issues

### Common Physics Problems

**Jittery Movement**:
- Increase solver iterations
- Reduce fixed timestep
- Check mass ratios between connected bodies

**Unstable Joints**:
- Verify joint configuration
- Adjust joint spring/damper settings
- Check mass distribution

**Tunneling Effects**:
- Reduce fixed timestep
- Increase solver iterations
- Use continuous collision detection

### Continuous Collision Detection

For fast-moving objects:

```csharp
using UnityEngine;

public class FastMovingObject : MonoBehaviour
{
    void Start()
    {
        Rigidbody rb = GetComponent<Rigidbody>();
        rb.collisionDetectionMode = CollisionDetectionMode.Continuous;
    }
}
```

## Physics Validation

### Real-World Comparison

Validate physics simulation against real robots:
- Compare movement patterns
- Verify force and torque requirements
- Test control algorithm performance
- Document parameter adjustments

### Parameter Tuning

Iteratively improve physics parameters:
- Start with realistic mass values
- Adjust friction coefficients based on materials
- Tune joint stiffness and damping
- Test with various scenarios

## Integration with ROS

### ROS# Physics Integration

When using ROS# for Unity-ROS communication:
- Synchronize physics timestep with ROS rate
- Convert Unity coordinate system to ROS coordinate system
- Handle transform synchronization properly
- Consider communication latency effects

Physics simulation in Unity provides the foundation for realistic robotic simulation. Proper configuration and understanding of physics parameters is essential for creating simulations that accurately reflect real-world robot behavior and enable effective development and testing of robotic systems.