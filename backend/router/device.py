from fastapi import APIRouter, Query
import service.device_service as device
import service.sensor_service as sensor

d_sv = device.device_service
s_sv = sensor.sensor_service
router = APIRouter()

@router.post("/device/fan") # fan?status=ON hoặc OFF
async def turn_fan(status: str = Query(...)):
    to_send = device.DeviceStatus.ON if status=="ON" else device.DeviceStatus.OFF
    print(to_send)
    await d_sv.setFanStatus(to_send)
    # Logging there
    return "* Turn the Fan "+ status

@router.post("/device/bulb") # bulb?status=ON hoặc OFF
async def turn_bulb(status: str = Query(...)):
    to_send = device.DeviceStatus.ON if status=="ON" else device.DeviceStatus.OFF
    await d_sv.setLightBulbStatus(to_send)
    return "* Turn the Light Bulb "+ status

@router.post("/mode") # ?status="AUTO" hoặc "MANUAL"
def set_mode(status: str = Query(...)):
    to_send = device.ControlMode.AUTO if status == "AUTO" else device.ControlMode.MANUAL
    d_sv.setMode(to_send)
    return "* Set Mode to " + status

