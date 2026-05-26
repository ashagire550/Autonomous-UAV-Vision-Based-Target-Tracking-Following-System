import asyncio
from mavsdk import System
from mavsdk.offboard import OffboardError, VelocityBodyYawspeed
from loguru import logger

class DroneController:
    def __init__(self, connection_url="udp://:14540"):
        self.drone = System()
        self.connection_url = connection_url
        self.is_connected = False

    async def connect(self):
        logger.info(f"Connecting to drone at {self.connection_url}...")
        await self.drone.connect(system_address=self.connection_url)
        
        async for state in self.drone.core.connection_state():
            if state.is_connected:
                logger.info("Drone connected!")
                self.is_connected = True
                break
        return True

    async def arm_and_takeoff(self, altitude=5.0):
        logger.info("Arming...")
        await self.drone.action.arm()
        
        logger.info(f"Taking off to {altitude}m...")
        await self.drone.action.set_takeoff_altitude(altitude)
        await self.drone.action.takeoff()
        
        # Wait for takeoff to complete (simplified)
        await asyncio.sleep(8) 
        logger.info("Takeoff complete.")

    async def start_offboard(self):
        logger.info("Starting offboard mode...")
        # Send a zero velocity setpoint before starting offboard
        await self.drone.offboard.set_velocity_body(
            VelocityBodyYawspeed(0.0, 0.0, 0.0, 0.0)
        )
        
        try:
            await self.drone.offboard.start()
            logger.info("Offboard mode started.")
        except OffboardError as error:
            logger.error(f"Starting offboard mode failed with error code: {error._result.result}")
            await self.drone.action.land()
            return False
        return True

    async def set_velocity(self, vx, vy, vz, yaw_speed):
        """
        Send velocity commands in Body frame.
        vx: forward velocity (m/s)
        vy: right velocity (m/s)
        vz: down velocity (m/s)
        yaw_speed: degrees/s
        """
        await self.drone.offboard.set_velocity_body(
            VelocityBodyYawspeed(vx, vy, vz, yaw_speed)
        )

    async def land(self):
        logger.info("Landing...")
        try:
            await self.drone.offboard.stop()
        except:
            pass
        await self.drone.action.land()

    async def get_battery(self):
        async for battery in self.drone.telemetry.battery():
            return battery.remaining_percent
