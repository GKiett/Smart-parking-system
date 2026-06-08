import cv2
import numpy as np
from ultralytics import YOLO

class LicensePlateRecognizer:
    def __init__(self, plate_model_path="weights/plate_best.pt", letter_model_path="weights/letter_best.pt"):
        """Load 2 models YOLOv8 lên bộ nhớ"""
        print("Đang load AI Models...")
        self.plate_model = YOLO(plate_model_path)
        self.letter_model = YOLO(letter_model_path)
        print("Load Models thành công!")

    def _read_plate(self, crop_img_bgr):
        """Hàm nội bộ để nhận diện và sắp xếp các ký tự từ ảnh biển số đã cắt"""
        results = self.letter_model(crop_img_bgr, imgsz=320, conf=0.3, verbose=False)

        if len(results[0].boxes) == 0:
            return "unknown"

        boxes = results[0].boxes.xyxy.cpu().numpy()
        classes = results[0].boxes.cls.cpu().numpy()
        names = self.letter_model.names

        chars = []
        for box, cls in zip(boxes, classes):
            x1, y1, x2, y2 = box
            char_str = names[int(cls)]
            chars.append({'x': x1, 'y': y1, 'char': char_str, 'h': y2 - y1})

        # Sắp xếp ký tự theo trục Y để chia thành các dòng (biển số có thể 1 hoặc 2 dòng)
        chars.sort(key=lambda item: item['y'])
        avg_h = sum(c['h'] for c in chars) / max(len(chars), 1)

        lines = [[chars[0]]]
        for i in range(1, len(chars)):
            if chars[i]['y'] - lines[-1][-1]['y'] > 0.4 * avg_h:
                lines.append([chars[i]])
            else:
                lines[-1].append(chars[i])

        # Sắp xếp ký tự theo trục X trên từng dòng và ghép chuỗi
        final_text = ""
        for line in lines:
            line.sort(key=lambda item: item['x'])
            final_text += "".join([c['char'] for c in line])

        return final_text

    def predict(self, image_path_or_bytes):
        """
        Hàm chính để predict hình ảnh (được gọi từ API server).
        Đầu vào có thể là đường dẫn ảnh hoặc bytes ảnh tải lên.
        """
        # Đọc ảnh thành mảng Numpy (nếu là file cứng)
        if isinstance(image_path_or_bytes, str):
            img_bgr = cv2.imread(image_path_or_bytes)
        else: # Nếu là dữ liệu ảnh upload qua API
            np_arr = np.frombuffer(image_path_or_bytes, np.uint8)
            img_bgr = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if img_bgr is None:
            return None

        # STAGE 1: Phát hiện vị trí biển số trên ảnh
        plate_results = self.plate_model(img_bgr, imgsz=640, conf=0.6, verbose=False)

        if len(plate_results[0].boxes) == 0:
            # Không thấy biển số => Fallback quét OCR toàn bộ ảnh thử
            lp = self._read_plate(img_bgr)
            return lp if lp != "unknown" else None

        # Lấy tọa độ biển số (Giả sử xe vào bãi chỉ thấy 1 biển số to nhất)
        box = plate_results[0].boxes.xyxy[0].cpu().numpy()
        x1, y1, x2, y2 = map(int, box)

        # Padding nới rộng bounding box một chút để không bị cắt lẹm viền chữ
        h, w, _ = img_bgr.shape
        px1, py1 = max(0, x1 - 2), max(0, y1 - 2)
        px2, py2 = min(w, x2 + 2), min(h, y2 + 2)

        crop_bgr = img_bgr[py1:py2, px1:px2]
        
        if crop_bgr.size == 0:
            return None

        # STAGE 2: OCR đọc từng ký tự trên ảnh crop
        lp = self._read_plate(crop_bgr)
        return lp if lp != "unknown" else None