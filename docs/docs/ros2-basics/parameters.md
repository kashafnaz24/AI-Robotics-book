---
sidebar_position: 5
---

# ROS 2 Parameters

Parameters provide a way to configure nodes at runtime, allowing for flexible and reusable robot applications. They enable changing node behavior without recompilation.

## Understanding Parameters

### What are Parameters?

Parameters in ROS 2 are named values that can be set at runtime to configure node behavior. They provide a way to:
- Configure node behavior without recompilation
- Adapt to different hardware or environments
- Tune algorithm parameters during operation
- Share configuration across multiple nodes

### Parameter Characteristics

- **Typed**: Each parameter has a specific data type
- **Node-specific**: Parameters belong to specific nodes
- **Runtime configurable**: Values can be changed while nodes are running
- **Hierarchical**: Support for parameter namespaces

## Parameter Types

### Basic Types

ROS 2 supports these parameter types:
- `bool`: Boolean values (true/false)
- `int`: Integer values
- `double`: Floating-point values
- `string`: Text values
- `byte_array`: Binary data
- `bool_array`: Arrays of boolean values
- `integer_array`: Arrays of integer values
- `double_array`: Arrays of floating-point values
- `string_array`: Arrays of string values

## Working with Parameters

### Declaring Parameters

Parameters should be declared in nodes for type safety:

```python
import rclpy
from rclpy.node import Node

class ParameterNode(Node):
    def __init__(self):
        super().__init__('parameter_node')

        # Declare parameters with default values
        self.declare_parameter('robot_name', 'my_robot')
        self.declare_parameter('max_velocity', 1.0)
        self.declare_parameter('use_sim_time', False)

        # Get parameter values
        self.robot_name = self.get_parameter('robot_name').value
        self.max_velocity = self.get_parameter('max_velocity').value
```

### Getting and Setting Parameters

```python
# Get a parameter value
param_value = self.get_parameter('param_name').value

# Set a parameter (from within the same node)
self.set_parameters([Parameter('param_name', Parameter.Type.STRING, 'new_value')])

# Get multiple parameters
params = self.get_parameters(['param1', 'param2', 'param3'])
```

## Parameter Tools

### Command Line Tools

ROS 2 provides command-line tools for parameter management:

```bash
# List parameters for a node
ros2 param list <node_name>

# Get a parameter value
ros2 param get <node_name> <param_name>

# Set a parameter value
ros2 param set <node_name> <param_name> <value>

# Dump all parameters to a file
ros2 param dump <node_name>

# Load parameters from a file
ros2 param load <node_name> <param_file.yaml>
```

## Parameter Files

### YAML Parameter Files

Parameters can be stored in YAML files:

```yaml
parameter_node:
  ros__parameters:
    robot_name: 'turtlebot4'
    max_velocity: 0.5
    use_sim_time: true
    sensors:
      camera_enabled: true
      lidar_range: [0.1, 30.0]
```

### Loading Parameters

Parameters can be loaded at startup:
```bash
# From command line
ros2 run my_package my_node --ros-args --params-file params.yaml

# In launch files
<node pkg="my_package" exec="my_node">
  <param from="params.yaml"/>
</node>
```

## Parameter Callbacks

### Parameter Change Callbacks

Nodes can be notified of parameter changes:

```python
from rclpy.parameter import Parameter

def parameter_callback(self, params):
    for param in params:
        if param.name == 'max_velocity' and param.type_ == Parameter.Type.DOUBLE:
            self.max_velocity = param.value
            self.get_logger().info(f'Max velocity changed to: {param.value}')
    return SetParametersResult(successful=True)

# Set the callback
self.set_parameters_callback(self.parameter_callback)
```

## Parameter Best Practices

### Parameter Design

- Use descriptive, consistent names
- Group related parameters with prefixes
- Provide sensible default values
- Document parameter meaning and valid ranges
- Validate parameter values in callbacks

### Performance Considerations

- Avoid frequent parameter changes in time-critical loops
- Cache parameter values locally when accessed frequently
- Use appropriate parameter types for the data
- Consider parameter update overhead in real-time systems

### Security and Safety

- Validate parameter values to prevent invalid configurations
- Implement parameter bounds checking
- Consider parameter persistence across restarts
- Protect critical parameters from unauthorized changes

## Advanced Parameter Concepts

### Parameter Descriptors

Parameter descriptors provide metadata and validation:

```python
from rcl_interfaces.msg import ParameterDescriptor

# Create a descriptor with constraints
descriptor = ParameterDescriptor(
    description='Maximum robot velocity in m/s',
    type=ParameterType.PARAMETER_DOUBLE,
    additional_constraints='Must be positive and less than 5.0',
    floating_point_range=[FloatingPointRange(from_value=0.0, to_value=5.0, step=0.1)]
)

# Declare parameter with descriptor
self.declare_parameter('max_velocity', 1.0, descriptor)
```

### Parameter Namespaces

Use namespaces to organize related parameters:
- Group sensor parameters: `sensors.camera.enabled`, `sensors.lidar.range`
- Group controller parameters: `controllers.arm.gains`, `controllers.base.speed`
- Group algorithm parameters: `navigation.planner.type`, `navigation.planner.timeout`

## Parameter Integration

### With Launch Files

Parameters integrate seamlessly with launch files:

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_package',
            executable='my_node',
            parameters=[
                {'robot_name': 'turtlebot4'},
                {'max_velocity': 0.5},
                'config/robot_params.yaml'
            ]
        )
    ])
```

### With Configuration Management

Parameters work with configuration management systems:
- Store common configurations in version control
- Use different parameter sets for different environments
- Implement parameter validation pipelines
- Support parameter migration between versions

## Troubleshooting Common Issues

### Parameter Access Problems

If parameters can't be accessed:
- Check parameter names for typos
- Verify parameter is declared before use
- Confirm node is running when accessing parameters
- Use `ros2 param list` to verify available parameters

### Type Mismatch Issues

If parameter types don't match:
- Check declared types match expected types
- Verify parameter files have correct syntax
- Use appropriate type conversion when needed
- Implement parameter validation callbacks

### Runtime Changes

For parameters that change during operation:
- Implement parameter callbacks for validation
- Consider the impact of parameter changes on ongoing operations
- Test parameter changes in safe environments first
- Document which parameters are safe to change at runtime

Parameters provide essential configuration capabilities for ROS 2 nodes, enabling flexible and adaptable robotic systems. Proper parameter design and management is crucial for creating maintainable and deployable robot applications.