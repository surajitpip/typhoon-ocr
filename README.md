# Thai OCR with Ollama

Python script สำหรับ OCR ภาษาไทยโดยใช้ Ollama กับ model Typhoon OCR

## Requirements

- Python 3.7+
- Ollama ติดตั้งและทำงานอยู่
- Model: `scb10x/typhoon-ocr1.5-3b`

## Installation

### 1. ติดตั้ง Dependencies

```bash
pip install -r requirements.txt
```

### 2. ตรวจสอบ Ollama และ Model

```bash
# ตรวจสอบว่า Ollama ทำงาน
ollama list

# ถ้ายังไม่มี model ให้ pull
ollama pull scb10x/typhoon-ocr1.5-3b
```

## Usage

### Basic Usage

```bash
python thai_ocr.py image.png
```

### Advanced Usage

```bash
# ระบุ model
python thai_ocr.py photo.jpg --model scb10x/typhoon-ocr1.5-3b

# ใช้ custom prompt
python thai_ocr.py document.png --prompt "แปลงข้อความในภาพเป็นตัวอักษร"

# บันทึกผลลัพธ์ลงไฟล์
python thai_ocr.py receipt.jpg --output result.txt

# ดูตัวเลือกทั้งหมด
python thai_ocr.py --help
```

## Python API Usage

```python
from thai_ocr import ThaiOCR

# สร้าง OCR instance
ocr = ThaiOCR()

# แปลงรูปเป็นข้อความ
try:
    text = ocr.extract_text("image.png")
    print(text)
except Exception as e:
    print(f"Error: {e}")

# ใช้ custom prompt
text = ocr.extract_text(
    "document.jpg",
    prompt="อ่านข้อความทั้งหมดในภาพนี้"
)

# ใช้ model อื่น
ocr = ThaiOCR(model_name="scb10x/typhoon-ocr1.5-3b")
```

## Features

- รองรับไฟล์รูปภาพหลายรูปแบบ (PNG, JPG, JPEG, BMP, GIF, TIFF)
- แปลงรูปเป็น base64 อัตโนมัติ
- จัดการ error ครบถ้วน:
  - ไฟล์ไม่พบ
  - Ollama ไม่ทำงาน
  - Model ไม่พบ
  - รูปภาพเสียหาย
- รองรับ custom prompt
- บันทึกผลลัพธ์ลงไฟล์
- สามารถใช้เป็น CLI หรือ Python library

## Error Handling

Script จะแสดง error message ที่ชัดเจนเมื่อเจอปัญหา:

- **Ollama ไม่ทำงาน**: แนะนำให้รัน `ollama serve`
- **Model ไม่พบ**: แนะนำให้รัน `ollama pull scb10x/typhoon-ocr1.5-3b`
- **ไฟล์ไม่พบ**: แสดงว่าไฟล์รูปภาพไม่มีอยู่
- **รูปแบบไม่รองรับ**: แสดงรูปแบบไฟล์ที่รองรับ

## Example Output

```
Processing image: receipt.png
Calling Ollama with model: scb10x/typhoon-ocr1.5-3b

==================================================
Extracted Text:
==================================================
ร้านอาหารไทย
ที่อยู่: 123 ถนนสุขุมวิท กรุงเทพฯ
โทร: 02-123-4567

รายการอาหาร
ผัดไทย         80 บาท
ต้มยำกุ้ง      120 บาท
ส้มตำ          60 บาท

รวม           260 บาท
==================================================
```

## Troubleshooting

### Ollama connection error

```bash
# เริ่ม Ollama service
ollama serve
```

### Model not found

```bash
# ดาวน์โหลด model
ollama pull scb10x/typhoon-ocr1.5-3b
```

### Import errors

```bash
# ติดตั้ง dependencies ใหม่
pip install -r requirements.txt
```

## License

MIT
