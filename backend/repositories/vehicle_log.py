from .base import BaseRepository
from datetime import datetime


class VehicleLogRepo(BaseRepository):
    def __init__(self):
        super().__init__("vehicle_log.json")

    def get_all(self):
        return self.data

    def add_log(self, student_id: str, status: int):
        new_log = {
            "datetime": datetime.now().strftime("%m:%d:%Y %H:%M:%S"),
            "student_id": student_id,
            "status": status
        }

        self.insertObject(new_log)
        return new_log