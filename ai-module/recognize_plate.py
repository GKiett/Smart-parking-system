from paddleocr import PaddleOCR

ocr = PaddleOCR(lang='en')

result = ocr.predict("test1.jpg")

print(result)
