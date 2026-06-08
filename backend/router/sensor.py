from fastapi import APIRouter
import service.device_service as device
import service.sensor_service as sensor

d_sv = device.device_service
s_sv = sensor.sensor_service
router = APIRouter()

@router.get("/sensor/data")
async def get_data():
    # the process in frontend API
    temp = await s_sv.getLastTemp()
    humid = await s_sv.getLastHumid()
    bright = await s_sv.getLastBright()
    
    # d_sv.process(temp, humid, bright)

    # --> return should be a json that contain 3 sensor data
    return {
        "temp": temp,
        "humid": humid,
        "bright": bright
    }