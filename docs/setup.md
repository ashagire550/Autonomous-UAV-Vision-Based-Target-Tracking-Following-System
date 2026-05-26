# Setup & Installation

This guide covers the installation of dependencies for the Autonomous UAV Vision-Based Target Tracking & Following System.

## Prerequisites
- Ubuntu 22.04 LTS (Recommended)
- Python 3.11+
- ROS 2 Humble

## 1. ArduPilot SITL Setup
Follow the official ArduPilot documentation to install the SITL environment:
```bash
git clone https://github.com/ArduPilot/ardupilot
cd ardupilot
./Tools/environment_install/install-prereqs-ubuntu.sh -y
. ~/.profile
```

## 2. Python Dependencies
Install the required Python libraries using the provided `requirements.txt`:
```bash
pip install -r requirements.txt
```

## 3. YOLOv8 Setup
The project will automatically download the YOLOv8 weights on first run, or you can place them in the `models/` directory manually.

## 4. Gazebo Plugin
If using Gazebo, ensure the ArduPilot Gazebo plugin is installed:
```bash
# Example for Gazebo Garden
sudo apt-get install libgz-sim7-dev
git clone https://github.com/ArduPilot/ardupilot_gazebo
cd ardupilot_gazebo
mkdir build && cd build
cmake ..
make -j4
sudo make install
```
