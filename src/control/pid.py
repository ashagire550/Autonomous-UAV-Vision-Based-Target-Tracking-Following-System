import time

class PIDController:
    def __init__(self, kp, ki, kd, output_limits=(None, None)):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.output_limits = output_limits
        
        self._prev_error = 0
        self._integral = 0
        self._last_time = time.time()

    def update(self, error):
        current_time = time.time()
        dt = current_time - self._last_time
        if dt <= 0:
            dt = 1e-3
            
        self._integral += error * dt
        derivative = (error - self._prev_error) / dt
        
        output = (self.kp * error) + (self.ki * self._integral) + (self.kd * derivative)
        
        # Apply limits
        min_out, max_out = self.output_limits
        if min_out is not None:
            output = max(min_out, output)
        if max_out is not None:
            output = min(max_out, output)
            
        self._prev_error = error
        self._last_time = current_time
        
        return output

    def reset(self):
        self._prev_error = 0
        self._integral = 0
        self._last_time = time.time()
