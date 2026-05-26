# System Architecture

The Autonomous UAV Vision-Based Target Tracking & Following System is designed with a modular architecture to separate perception, orchestration, and hardware control.

## Overview Diagram

```mermaid
graph TD
    A[Camera Stream / SITL] --> B[Perception Module]
    B -->|Bounding Boxes| C[Target Detector]
    C -->|Offset/Size| D[Visual Servoing]
    D -->|Velocity Commands| E[Agent Orchestrator]
    E -->|MAVLink| F[ArduPilot SITL / Drone]
    F -->|Telemetry| G[Data Logger]
    G -->|CSV| H[Post-Flight Analysis]
```

## Modules

### 🧠 Perception (`src/perception/`)
Uses **YOLOv8** for real-time object detection and **ByteTrack** for temporal consistency. It calculates the relative offset of the target from the camera center.

### 🎯 Control (`src/control/`)
Implements **PID controllers** for precision visual servoing.
- **Yaw PID**: Centers the target horizontally.
- **Pitch/Forward PID**: Maintains a target distance by scaling the target's visual height.

### 🤖 AeroTracker (`src/AeroTracker/`)
The high-level state machine and orchestrator. It manages mission phases like Takeoff, Search, Follow, and Land.

### 🎮 Navigation (`src/navigation/`)
Abstracts the hardware interface using **MAVSDK**. It handles connection, arming, and the offboard control loop.

### 📊 Telemetry (`src/telemetry/`)
Synchronous and asynchronous logging of flight data for performance evaluation.
