#!/bin/bash

# Autonomous UAV Vision-Based Target Tracking & Following System Simulation Launch Script (ArduPilot Edition)
# Requires: ArduPilot (Copter), Gazebo, and ROS 2 Humble

echo "🚀 Launching Autonomous UAV Tracking System SITL Environment..."

# Find ArduPilot directory (adjust if necessary)
ARDUPILOT_DIR=~/ardupilot

if [ ! -d "$ARDUPILOT_DIR" ]; then
    echo "❌ ArduPilot directory not found at $ARDUPILOT_DIR"
    exit 1
fi

# 1. Start ArduPilot SITL with Gazebo
# -v ArduCopter: Specifies the vehicle type
# -f gazebo-iris: Specifies the frame for gazebo
# --map --console: Optional, but helpful for debugging
echo "Starting ArduCopter SITL..."
cd $ARDUPILOT_DIR/ArduCopter
sim_vehicle.py -v ArduCopter -f gazebo-iris --model gazebo-iris --out=udp:127.0.0.1:14540 &

# 2. Wait for SITL to initialize
echo "Waiting for SITL initialization..."
sleep 10

# 3. Source ROS 2 (If using ROS 2 for vision/bridge)
source /opt/ros/humble/setup.bash

echo "✅ ArduPilot SITL is booting up."
echo "Use 'python main.py' in a new terminal once the 'APM: EKF3' is healthy."
