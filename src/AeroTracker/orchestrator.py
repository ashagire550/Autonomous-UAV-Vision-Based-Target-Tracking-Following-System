import asyncio
import cv2
import yaml
import time
from loguru import logger
from src.perception.detector import TargetDetector
from src.control.visual_servoing import VisualServoing
from src.navigation.drone_controller import DroneController
from src.telemetry.data_logger import DataLogger

class AeroTracker:
    def __init__(self, config_path="config/default.yaml"):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
            
        self.detector = TargetDetector(
            model_path=self.config['perception']['model_path'],
            conf=self.config['perception']['confidence_threshold']
        )
        self.servoing = VisualServoing(self.config)
        self.drone = DroneController(connection_url=self.config['navigation']['connection_url'])
        
        # Telemetry Logger
        if self.config['telemetry']['save_csv']:
            self.logger = DataLogger()
        else:
            self.logger = None
            
        self.running = False
        self.target_id = None

    async def run(self):
        # 1. Connect to Drone
        if not await self.drone.connect():
            return

        # 2. Setup Camera
        cap = cv2.VideoCapture(0) # Default to first camera or SITL stream
        if not cap.isOpened():
            logger.error("Could not open camera stream.")
            return

        # 3. Takeoff & Start Offboard
        await self.drone.arm_and_takeoff(altitude=self.config['navigation']['takeoff_altitude'])
        if not await self.drone.start_offboard():
            return

        self.running = True
        logger.info("Autonomous UAV Tracking System Active. Starting pursuit loop...")

        try:
            while self.running:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Perception
                detections, annotated = self.detector.process_frame(frame)
                offset_info = self.detector.get_target_offset(detections, target_id=self.target_id, frame_shape=frame.shape)
                
                # Decision & Control
                if offset_info:
                    self.target_id = offset_info['tracker_id'] # Lock onto first detected/largest target
                    vx, vy, vz, yaw_rate = self.servoing.calculate_commands(offset_info)
                    
                    # Command Drone
                    await self.drone.set_velocity(vx, vy, vz, yaw_rate)
                    
                    # Telemetry Logging
                    if self.logger:
                        self.logger.log_state(
                            timestamp=time.time(),
                            target_id=self.target_id,
                            offset_x=offset_info['offset_x'],
                            offset_y=offset_info['offset_y'],
                            vx=vx,
                            yaw_rate=yaw_rate,
                            altitude=self.config['navigation']['takeoff_altitude'] # Placeholder for real altitude
                        )

                    # UI Overlay (Visual Dash)
                    cv2.rectangle(annotated, (10, 10), (300, 100), (0, 0, 0), -1) # Background
                    cv2.putText(annotated, f"TARGET: LOCKED ({self.target_id})", (20, 35), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    cv2.putText(annotated, f"SPD/YAW: {vx:.1f}m/s | {yaw_rate:.1f}d/s", (20, 60), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                    
                    # Draw a center crosshair
                    h, w, _ = frame.shape
                    cv2.line(annotated, (w//2-10, h//2), (w//2+10, h//2), (255, 255, 255), 1)
                    cv2.line(annotated, (w//2, h//2-10), (w//2, h//2+10), (255, 255, 255), 1)
                else:
                    # Hover if target lost
                    await self.drone.set_velocity(0, 0, 0, 0)
                    cv2.putText(annotated, "Target: LOST - SEARCHING...", (20, 30), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

                # Visualization
                if self.config['telemetry']['visualization']:
                    cv2.imshow("AeroTracker Dashboard", annotated)
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        self.running = False

                await asyncio.sleep(0.01) # Yield to event loop

        except Exception as e:
            logger.exception(f"Error in main loop: {e}")
        finally:
            logger.info("Shutting down agent...")
            if self.logger:
                self.logger.close()
            await self.drone.land()
            cap.release()
            cv2.destroyAllWindows()

if __name__ == "__main__":
    agent = AeroTracker()
    asyncio.run(agent.run())
