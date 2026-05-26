# Running Simulation

The Autonomous UAV Vision-Based Target Tracking & Following System uses ArduPilot SITL and Gazebo for high-fidelity simulation.

## 1. Launching SITL
Use the provided launch script to start ArduCopter and Gazebo:
```bash
./simulation/launch_sim.sh
```

Wait until the console shows:
`APM: EKF3 active`
`APM: AHRS healthy`

## 2. Running the System
In a separate terminal, launch the system orchestrator:
```bash
python main.py --config config/default.yaml
```

## 3. Monitoring
- **Visual Dashboard**: A Window titled "Antigravity Agent Dashboard" will appear showing the detection HUD.
- **Console Logs**: Real-time status updates from the Agent and MAVSDK.
- **CSV Logs**: Detailed telemetry will be saved in `telemetry_logs/`.

## 4. Key Commands
- `q`: Press 'q' in the dashboard window to trigger an autonomous landing and shutdown.
- `Ctrl+C`: Terminates the Python script.
