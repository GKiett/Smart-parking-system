from enum import Enum
import service.adafruit_service as ada

gateway = ada.adafruit

THRESHOLD_TEMP_TOP = 35
THRESHOLD_TEMP_BOTTOM = 28

THRESHOLD_BRIGHT_TOP = 80
THRESHOLD_BRIGHT_BOTTOM = 20

class DeviceStatus(Enum):
    ON = 1
    OFF = 0

class ControlMode(Enum):
    AUTO = 1
    MANUAL = 0

class DeviceService:
    def __init__(self):
        self.fan_status = DeviceStatus.OFF
        self.bulb_status = DeviceStatus.OFF
        self.mode = ControlMode.MANUAL

    async def setFanStatus(self,status = DeviceStatus.OFF):
        to_send = "ON" if status==DeviceStatus.ON else "OFF"
        self.fan_status = status
        await gateway.writeData("dadntrangthaiquat", to_send)
        # Logging there

    async def setLightBulbStatus(self, status = DeviceStatus.OFF):
        to_send = "ON" if status==DeviceStatus.ON else "OFF"
        self.bulb_status = status
        await gateway.writeData("dadntrangthaiden", to_send)
        # Logging there

    def setMode(self, mode = ControlMode.MANUAL):
        self.mode = mode
        # Logging there

    def getMode(self):
        return self.mode.value # as int
    
    async def process(self, temp, humid, bright):
        if (self.mode == ControlMode.AUTO):
            # Temp processing
            if (temp > THRESHOLD_TEMP_TOP 
                and self.fan_status != DeviceStatus.ON):
                await self.setFanStatus(self, DeviceStatus.ON)
            elif (temp < THRESHOLD_TEMP_BOTTOM 
                and self.fan_status != DeviceStatus.OFF):
                await self.setFanStatus(self, DeviceStatus.OFF)
            # light processing
            if (bright < THRESHOLD_BRIGHT_BOTTOM
                and self.bulb_status != DeviceStatus.ON):
                await self.setLightBulbStatus(self, DeviceStatus.ON)
            elif (bright > THRESHOLD_BRIGHT_TOP 
                and self.bulb_status != DeviceStatus.OFF):
                await self.setLightBulbStatus(self, DeviceStatus.OFF)
            pass
        elif (self.mode == ControlMode.MANUAL):
            pass
        else:
            pass

device_service = DeviceService()