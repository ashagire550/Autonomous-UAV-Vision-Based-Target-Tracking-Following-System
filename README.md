# Autonomous UAV Vision-Based Target Tracking & Following System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![ROS 2 Humble](https://img.shields.io/badge/ROS2-Humble-orange.svg)](https://docs.ros.org/en/humble/index.html)

> A modular AI-powered agent that enables UAVs to detect, track, and autonomously pursue dynamic targets in real-time using state-of-the-art computer vision and visual servoing.

---

## 🚁 Overview

**Autonomous UAV Vision-Based Target Tracking & Following System** is a complete, standalone UAV autonomy project focused on **real-time vision-based tracking and pursuit**. It transforms a drone into an intelligent agent capable of following people, vehicles, or other objects autonomously.

Built with clean architecture and production-grade practices, this project demonstrates strong expertise in **UAV Robotics, Computer Vision, AI Agents, and Simulation**.

---

## ✨ Features

- 🧠 **Real-time YOLOv8** object detection with **ByteTrack** multi-object tracking.
- 🎯 **Visual Servoing** – Converts visual error into precision velocity commands.
- 🤖 **Intelligent Agent Architecture** – Centralized decision-making (`AeroTracker`).
- 🌐 **ArduPilot SITL** support for high-fidelity simulation.
- 🎮 **MAVSDK Integration** for real hardware control.
- 📊 **Comprehensive Telemetry** – Real-time metrics, CSV logging, and visualization.
- 🧩 **Modular & Extensible** – Easily swap perception models or control strategies.

---

## 🛠 Tech Stack

| **Layer** | **Technologies** |
| :--- | :--- |
| **Perception** | Ultralytics YOLOv8, OpenCV, Supervision |
| **Simulation** | **ArduPilot SITL**, **Gazebo Garden**, ROS 2 |
| **Control** | MAVSDK, PID Controllers |
| **Agent** | Python 3.11, Custom Agent Orchestrator |
| **Telemetry** | Real-time metrics, CSV logging, Visualization |
| **Tools** | Git, Docker, VS Code, Jupyter |

---

## 📂 Project Structure

```bash
modular-uav-autonomous-tracking-system/
├── src/
│   ├── AeroTracker/    # Core intelligence & state machines
│   ├── perception/     # YOLOv8 + ByteTrack implementation
│   ├── navigation/     # Path planning & target state estimation
│   ├── control/        # PID / Visual Servoing logic
│   ├── telemetry/      # Logging & data visualization
│   └── utils/          # Shared helpers
├── config/             # YAML configurations for mission/perception
├── models/             # Pre-trained YOLOv8 weights
├── simulation/         # ArduPilot + Gazebo scripts
├── docs/               # Detailed Documentation
│   ├── architecture.md
│   ├── setup.md
│   └── simulation.md
├── notebooks/          # Research & prototyping
├── main.py             # Entry point
├── requirements.txt    # Dependency list
├── README.md           # Documentation
└── .gitignore
```

---

## 🚀 Quick Start

### Prerequisites
- ArduPilot SITL
- Python 3.11+
- ROS 2 Humble

### Installation
```bash
git clone https://github.com/ashagire550/modular-uav-autonomous-tracking-system.git
cd modular-uav-autonomous-tracking-system
pip install -r requirements.txt
```

### Running Simulation
```bash
python main.py --mode simulation --target person
```

---

## 📖 Documentation
For in-depth guides, please refer to the `docs/` directory:
- [System Architecture](docs/architecture.md)
- [Setup & Installation](docs/setup.md)
- [Running Simulation](docs/simulation.md)

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📜 License
This project is licensed under the MIT License.
