from .pid import PIDController
from loguru import logger

class VisualServoing:
    def __init__(self, config):
        """
        Visual Servoing module to keep the target centered and at a specific distance.
        """
        self.config = config
        
        # PID for Yaw (horizontal centering)
        self.yaw_pid = PIDController(
            kp=config['control']['yaw_kP'],
            ki=config['control']['yaw_kI'],
            kd=config['control']['yaw_kD'],
            output_limits=(-60.0, 60.0) # degrees/s
        )
        
        # PID for Pitch (forward/backward to maintain distance/height ratio)
        # Higher height ratio means target is closer.
        # target_ratio is the desired size of the bounding box relative to frame height.
        self.target_ratio = 0.4 # Default: target should occupy 40% of frame height
        self.pitch_pid = PIDController(
            kp=config['control']['pitch_kP'],
            ki=config['control']['pitch_kI'],
            kd=config['control']['pitch_kD'],
            output_limits=(-config['control']['max_velocity'], config['control']['max_velocity'])
        )

    def calculate_commands(self, offset_info):
        """
        Calculates the velocity commands based on detection offset.
        offset_info: dict from detector.get_target_offset
        """
        if offset_info is None:
            return 0.0, 0.0, 0.0, 0.0 # vx, vy, vz, yaw_rate
            
        # 1. Yaw Rate (center the target horizontally)
        # offset_x is [-1, 1], we want it to be 0
        yaw_rate = self.yaw_pid.update(offset_info['offset_x'])
        
        # 2. Forward Velocity (maintain distance)
        # height_ratio is how big it is. If height_ratio < target_ratio, move forward.
        # error = target_ratio - height_ratio
        dist_error = self.target_ratio - offset_info['height_ratio']
        vx = self.pitch_pid.update(dist_error)
        
        # 3. Vertical Velocity (center target vertically)
        # offset_y is [-1, 1], we want it to be 0
        # If offset_y > 0 (target is low in frame), drone should go down or tilt.
        # For simplicity, let's keep altitude constant or map to vz if needed.
        vz = 0.0 # Typically handled by altitude hold unless doing full 3D visual servoing
        
        vy = 0.0 # Lateral velocity - usually handled by yawing towards target
        
        return vx, vy, vz, yaw_rate

    def reset(self):
        self.yaw_pid.reset()
        self.pitch_pid.reset()
