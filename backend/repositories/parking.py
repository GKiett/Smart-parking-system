from .base import BaseRepository

class ParkingRepo(BaseRepository):
    def __init__(self):
        super().__init__("parking.json")
        self.MAX_CAPACITY = 30 # Sức chứa tối đa

    def get_current_count(self) -> int:
        return len(self.data)
        
    def get_available_spots(self) -> int:
        return self.MAX_CAPACITY - self.get_current_count()

    def add_vehicle(self, mssv: str, bien_so: str, time_in: str):
        """Thêm xe vào bãi đỗ"""
        new_record = {
            "mssv": mssv,
            "bien_so": bien_so,
            "thoi_gian_vao": time_in
        }
        self.insertObject(new_record)
        return new_record

    def remove_vehicle(self, mssv: str, bien_so: str):
        """Xóa xe khỏi bãi đỗ khi xe ra"""
        clean_bien_so = bien_so.replace("-", "").replace(".", "").replace(" ", "")
        for i, record in enumerate(self.data):
            # Xử lý chuỗi biển số lưu trong DB để khớp với đầu vào
            db_bien_so = record.get('bien_so', '').replace("-", "").replace(".", "").replace(" ", "")
            if record.get('mssv') == mssv and db_bien_so == clean_bien_so:
                removed_car = self.data.pop(i)
                self.saveFile()
                return removed_car
        return None