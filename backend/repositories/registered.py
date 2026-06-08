from .base import BaseRepository

class RegisteredRepo(BaseRepository):
    def __init__(self):
        super().__init__("registered_plate.json")

    def check_valid_vehicle(self, mssv: str, bien_so: str) -> bool:
        """Kiểm tra xem mssv và biển số có khớp với dữ liệu đăng ký không"""
        # Xóa khoảng trắng/dấu gạch để so sánh chính xác hơn
        clean_bien_so = bien_so.replace("-", "").replace(".", "").replace(" ", "")
        for record in self.data:
            if record.get('mssv') == mssv and record.get('bien_so') == clean_bien_so:
                return True
        return False