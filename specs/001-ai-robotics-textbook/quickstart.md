# Quickstart Guide: AI Robotics Textbook

## Prerequisites

1. **System Requirements**:
   - Ubuntu 20.04/22.04, Windows 10/11, or macOS 12+
   - 16GB+ RAM recommended
   - NVIDIA GPU with CUDA support (for NVIDIA Isaac)
   - Python 3.11+
   - Node.js 18+

2. **Install ROS 2** (Humble Hawksbill):
   ```bash
   # Ubuntu
   sudo apt update && sudo apt install curl gnupg lsb-release
   sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
   sudo apt update
   sudo apt install ros-humble-desktop
   ```

3. **Install Additional Dependencies**:
   ```bash
   pip install fastapi uvicorn openai qdrant-client
   npm install @docusaurus/core
   ```

## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Set up the documentation site**:
   ```bash
   cd docs
   npm install
   npm run start
   ```

3. **Set up the backend**:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn src.main:app --reload
   ```

4. **Configure Qdrant vector store**:
   - Sign up for Qdrant Cloud
   - Create a new collection for textbook content
   - Update `backend/src/config.py` with your Qdrant credentials

5. **Set up OpenAI API**:
   - Get an OpenAI API key
   - Add to your environment variables: `OPENAI_API_KEY=your-key-here`

## Running Simulations

1. **ROS 2 Simulation**:
   ```bash
   source /opt/ros/humble/setup.bash
   cd ros2_packages
   colcon build
   source install/setup.bash
   ros2 launch humanoid_control simulation.launch.py
   ```

2. **Unity Simulation**:
   - Open the Unity project in Unity Hub
   - Load the humanoid robotics scene
   - Run the simulation

3. **NVIDIA Isaac**:
   - Install Isaac Gym
   - Run the humanoid control examples

## Documentation Development

1. **Add new textbook content**:
   - Create new markdown files in `docs/docs/`
   - Update `docs/sidebars.js` to include the new content in navigation

2. **Build documentation**:
   ```bash
   cd docs
   npm run build
   ```

## AI Chatbot Integration

1. **Start the backend**:
   ```bash
   cd backend
   uvicorn src.main:app --reload
   ```

2. **Query the AI**:
   ```bash
   curl -X POST http://localhost:8000/ai/query \
     -H "Content-Type: application/json" \
     -d '{"query": "Explain humanoid robot control using ROS 2", "context": "textbook-section-1"}'
   ```

## Troubleshooting

- **ROS 2 issues**: Ensure you've sourced the ROS environment (`source /opt/ros/humble/setup.bash`)
- **Unity errors**: Check that you're using a compatible Unity version (2022.3 LTS recommended)
- **Qdrant connection**: Verify your API key and network connectivity
- **AI responses slow**: Check your OpenAI API rate limits