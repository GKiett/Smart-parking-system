import json
import os

class BaseRepository:
    def __init__(self, filename):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.file_path = os.path.join(base_dir, "data", filename)
        self.data = self.loadFile()

    def loadFile(self):
        """Load dữ liệu từ file JSON"""
        if not os.path.exists(self.file_path):
            return []
        with open(self.file_path, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def saveFile(self):
        """Lưu trạng thái dữ liệu hiện tại xuống file JSON"""
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def insertObject(self, obj):
        """Thêm một đối tượng mới"""
        self.data.append(obj)
        self.saveFile()