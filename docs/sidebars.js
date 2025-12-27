// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    {
      type: 'category',
      label: 'AI Robotics: From Foundations to Advanced Humanoid Systems',
      collapsible: false,
      items: [
        'intro', // Chapter 1
        {
          type: 'category',
          label: 'Part I: Foundations',
          collapsible: true,
          items: [
            'foundations/intro', // Chapter 2
            'foundations/basics', // Chapter 2 (continued)
            'foundations/control-theory', // Chapter 3
            'action-tutorials/intro', // Chapter 4 - ROS 2 for Distributed Robotics
          ],
        },
        {
          type: 'category',
          label: 'Part II: Simulation and Development',
          collapsible: true,
          items: [
            'gazebo-sim/intro', // Chapter 5 - Gazebo Simulation
            'isaac-sim/intro', // Chapter 6 - Unity and NVIDIA Isaac
            // Chapter 7 would go here if we had a specific file for it
          ],
        },
        {
          type: 'category',
          label: 'Part III: Perception and Intelligence',
          collapsible: true,
          items: [
            // Future chapters on perception, computer vision, etc.
          ],
        },
        {
          type: 'category',
          label: 'Part IV: Advanced Applications',
          collapsible: true,
          items: [
            'intermediate/locomotion', // Chapter 12 - Humanoid Locomotion
            'advanced/locomotion', // Chapter 14 - Advanced Control Techniques
            'advanced/intro', // Chapter 15 - System Integration and Deployment
          ],
        },
        {
          type: 'category',
          label: 'Part V: Implementation and Future Directions',
          collapsible: true,
          items: [
            'conclusion', // Chapter 16 - The Future of AI Robotics
          ],
        },
      ],
    },
  ],
};

module.exports = sidebars;