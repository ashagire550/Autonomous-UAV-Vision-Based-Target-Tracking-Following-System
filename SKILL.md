---
name: autonomous_uav_tracking_control
description: Skills for managing and operating the Autonomous UAV Vision-Based Target Tracking & Following System.
---

# Autonomous UAV Tracking & Following Skills

This skill set provides instructions for developing, testing, and deploying the Autonomous UAV Vision-Based Target Tracking & Following System.

## Core Capabilities
- **Perception**: Initializing YOLOv8 and ByteTrack nodes.
- **Control**: Tweaking PID parameters for visual servoing.
- **Simulation**: Launching ArduPilot SITL and Gazebo environments.
- **Telemetry**: Monitoring flight health and tracking performance.

## Usage Guide

### 1. Initializing Detection
To test the perception pipeline independently:
```bash
python -m src.perception.detector --source <camera_index_or_video>
```

### 2. Tuning PID Controllers
Modify `config/control.yaml` to adjust:
- `kP`, `kI`, `kD` for Pitch (to maintain distance)
- `kP` for Yaw (to center target)
- `kP` for Vertical (to maintain altitude)

### 3. Simulation Launch
Ensure ROS 2 Humble is sourced:
```bash
source /opt/ros/humble/setup.bash
./simulation/launch_sim.sh
```

### 4. Running the Full System
```bash
python main.py --config config/default.yaml
```

## Troubleshooting
- **Low FPS**: Ensure TensorRT is installed or use `yolov8n.pt`.
- **MAVLink Timeout**: Check connection string in `config/navigation.yaml`.
- **Tracking Drift**: Adjust ByteTrack association threshold in `config/perception.yaml`.
