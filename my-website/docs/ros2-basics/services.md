---
sidebar_position: 4
---

# ROS 2 Services

Services provide a request-response communication pattern in ROS 2, where a client sends a request and waits for a response from a service server. This synchronous communication is ideal for operations that require a specific result.

## Understanding Services

### What are Services?

Services in ROS 2 implement a synchronous request-response communication pattern:
- Service clients send requests to service servers
- Service servers process requests and send responses
- Clients wait (block) for responses
- Only one service server should exist for each service name

### Service Characteristics

- **Synchronous**: Client waits for response
- **Request-Response**: Defined request and response types
- **Blocking**: Client is blocked until response received
- **One-to-One**: One server per service name (typically)

## Service Communication Pattern

### Request-Response Model

The service model works as follows:
1. Service server advertises a service
2. Service client calls the service with a request
3. Service server processes the request
4. Service server sends response back to client
5. Client receives response and continues execution

### Service Interface

```
Service Client → Request → Service Server → Process → Response → Service Client
```

## Service Types

### Standard Service Types

ROS 2 provides standard service types:
- `std_srvs`: Common services (Empty, Trigger, SetBool, etc.)
- Custom service types defined by users

### Custom Service Types

Service types are defined in `.srv` files with two parts:
```
# Request
string name
int32 value
---
# Response
bool success
string message
```

## Working with Services

### Creating Service Servers

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class ServiceServer(Node):
    def __init__(self):
        super().__init__('service_server')

        # Create service
        self.srv = self.create_service(
            AddTwoInts,
            'add_two_ints',
            self.add_two_ints_callback
        )

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {request.a} + {request.b} = {response.sum}')
        return response
```

### Creating Service Clients

```python
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class ServiceClient(Node):
    def __init__(self):
        super().__init__('service_client')

        # Create client
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')

        # Wait for service to be available
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')

        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()
```

## Service Tools

### Command Line Tools

ROS 2 provides command-line tools for service inspection:

```bash
# List all services
ros2 service list

# Show service type
ros2 service type <service_name>

# Call a service
ros2 service call <service_name> <service_type> <request_data>

# Show service info
ros2 service info <service_name>
```

## Asynchronous Service Calls

For non-blocking service calls, use futures:

```python
def send_async_request(self, a, b):
    self.req.a = a
    self.req.b = b
    future = self.cli.call_async(self.req)
    future.add_done_callback(self.service_response_callback)

def service_response_callback(self, future):
    response = future.result()
    self.get_logger().info(f'Result: {response.sum}')
```

## Service Best Practices

### When to Use Services

Services are appropriate for:
- Operations that return a specific result
- Configuration or setup operations
- Operations that should complete before continuing
- Commands that change system state
- Queries that return current information

### Service Design

- Keep service calls relatively fast (under 1 second if possible)
- Design clear, specific request and response types
- Handle errors gracefully with appropriate return values
- Document expected behavior and timing

### Error Handling

- Return appropriate error codes in responses
- Log errors on the service server side
- Handle timeout scenarios on the client side
- Implement retry logic if appropriate

## Services vs. Topics vs. Actions

### When to Use Each

- **Topics**: Continuous data streams, asynchronous communication
- **Services**: Request-response, synchronous operations, immediate results
- **Actions**: Long-running tasks with feedback, cancellable operations

### Service Limitations

- Not suitable for high-frequency operations
- Blocking nature can cause delays
- Single server limitation for each service name
- No built-in feedback during processing

## Advanced Service Concepts

### Service Callback Groups

Organize service callbacks for better concurrency:
- Reentrant callback groups for concurrent execution
- Mutually exclusive callback groups for resource protection
- Mixed callback groups for complex scenarios

### Service Introspection

Monitor service performance and usage:
- Track call frequency and response times
- Monitor error rates and failure patterns
- Analyze resource usage during service calls

## Troubleshooting Common Issues

### Service Connection Problems

If clients can't reach services:
- Check service names for typos
- Verify service and client are on same ROS domain
- Confirm service server is running
- Use `ros2 service list` to verify service exists

### Performance Issues

For slow service responses:
- Profile the service server implementation
- Check for blocking operations in service callbacks
- Consider if a service is the right communication pattern
- Monitor system resource usage

### Timeout Issues

If service calls timeout:
- Increase timeout values appropriately
- Check if service server is overloaded
- Verify network connectivity for distributed systems
- Consider implementing retry logic

Services provide essential synchronous communication capabilities in ROS 2 systems, enabling operations that require specific results before continuing. Proper use of services, combined with topics and actions, creates robust and responsive robotic applications.