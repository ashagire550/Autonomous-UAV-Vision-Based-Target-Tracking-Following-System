import os
import pandas as pd
from datetime import datetime
from loguru import logger

class DataLogger:
    def __init__(self, output_dir="telemetry_logs"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        self.filename = os.path.join(
            output_dir, 
            f"telemetry_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        self.data_buffer = []
        logger.info(f"Telemetry logging started at {self.filename}")

    def log_state(self, timestamp, target_id, offset_x, offset_y, vx, yaw_rate, altitude):
        """
        Record a single state entry.
        """
        entry = {
            "timestamp": timestamp,
            "target_id": target_id,
            "offset_x": offset_x,
            "offset_y": offset_y,
            "vx": vx,
            "yaw_rate": yaw_rate,
            "altitude": altitude
        }
        self.data_buffer.append(entry)
        
        # Periodically save to disk to prevent data loss
        if len(self.data_buffer) % 50 == 0:
            self.save()

    def save(self):
        if not self.data_buffer:
            return
            
        df = pd.DataFrame(self.data_buffer)
        # Append if file exists, else write header
        if os.path.exists(self.filename):
            df.to_csv(self.filename, mode='a', header=False, index=False)
        else:
            df.to_csv(self.filename, index=False)
            
        self.data_buffer = [] # Clear buffer after saving
        logger.debug("Telemetry data saved to disk.")

    def close(self):
        self.save()
        logger.info(f"Telemetry logging closed. Data saved to {self.filename}")
