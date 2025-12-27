export const mockContent = [
  {
    id: "1",
    title: "Introduction to Robotics",
    content: "An overview of robotics fundamentals...",
    level: "foundational",
    category: "theory",
    prerequisites: [],
    related_simulations: [],
    learning_objectives: ["Understand basic robotics concepts", "Identify robot components"],
    duration_estimate: 30
  },
  {
    id: "2",
    title: "Robot Kinematics",
    content: "Understanding forward and inverse kinematics...",
    level: "intermediate",
    category: "theory",
    prerequisites: ["1"],
    related_simulations: ["sim-kinematics"],
    learning_objectives: ["Calculate forward kinematics", "Solve inverse kinematics"],
    duration_estimate: 45
  },
  {
    id: "3",
    title: "PID Control Basics",
    content: "Introduction to Proportional-Integral-Derivative control...",
    level: "foundational",
    category: "implementation",
    prerequisites: [],
    related_simulations: ["sim-pid"],
    learning_objectives: ["Implement basic PID controller", "Tune PID parameters"],
    duration_estimate: 60
  },
  {
    id: "4",
    title: "Computer Vision for Robots",
    content: "Using cameras and image processing for robot perception...",
    level: "advanced",
    category: "ai-integration",
    prerequisites: ["1", "3"],
    related_simulations: ["sim-vision"],
    learning_objectives: ["Process camera images", "Detect objects in images"],
    duration_estimate: 90
  },
  {
    id: "5",
    title: "ROS2 Communication",
    content: "Understanding topics, services, and actions in ROS2...",
    level: "intermediate",
    category: "implementation",
    prerequisites: ["1"],
    related_simulations: ["sim-ros"],
    learning_objectives: ["Create ROS2 nodes", "Implement publishers and subscribers"],
    duration_estimate: 75
  },
  {
    id: "6",
    title: "Humanoid Locomotion",
    content: "Advanced techniques for bipedal walking...",
    level: "advanced",
    category: "implementation",
    prerequisites: ["2", "5"],
    related_simulations: ["sim-walking"],
    learning_objectives: ["Implement walking controller", "Maintain balance during locomotion"],
    duration_estimate: 120
  },
  {
    id: "7",
    title: "Simulation Environments",
    content: "Using Gazebo and other simulators...",
    level: "foundational",
    category: "simulation",
    prerequisites: [],
    related_simulations: [],
    learning_objectives: ["Set up simulation environments", "Configure robot models in simulation"],
    duration_estimate: 40
  },
  {
    id: "8",
    title: "Vision-Language-Action Systems",
    content: "Integrating perception, reasoning, and action...",
    level: "advanced",
    category: "ai-integration",
    prerequisites: ["4", "6"],
    related_simulations: ["sim-vlas"],
    learning_objectives: ["Design VLAS architectures", "Implement multimodal integration"],
    duration_estimate: 150
  }
];