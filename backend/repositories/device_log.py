from .base import BaseRepository
from datetime import datetime


class DeviceLogRepo(BaseRepository):
    def __init__(self):
        super().__init__("device_log.json")

    def get_all(self):
        return self.data

    def add_log(self, device: str, status: int, sensor_value: float):
        new_log = {
            "datetime": datetime.now().strftime("%m:%d:%Y %H:%M:%S"),
            "device": device,
            "status": status,
            "sensor_value": sensor_value
        }

        self.insertObject(new_log)
        return new_log