#!/usr/bin/env python3
"""
Example usage of Thai OCR script
"""

from thai_ocr import ThaiOCR
from pathlib import Path


def example_basic():
    """Basic OCR example"""
    print("=== Basic OCR Example ===\n")

    ocr = ThaiOCR()

    # ตัวอย่าง: ถ้ามีไฟล์ image.png
    image_path = "image.png"

    if Path(image_path).exists():
        try:
            text = ocr.extract_text(image_path)
            print("Extracted text:")
            print(text)
        except Exception as e:
            print(f"Error: {e}")
    else:
        print(f"Image file '{image_path}' not found")
        print("Please provide an image file to test OCR")


def example_custom_prompt():
    """OCR with custom prompt"""
    print("\n=== Custom Prompt Example ===\n")

    ocr = ThaiOCR()
    image_path = "document.png"

    if Path(image_path).exists():
        try:
            # ใช้ prompt ภาษาไทย
            text = ocr.extract_text(
                image_path,
                prompt="กรุณาอ่านและแปลงข้อความทั้งหมดในภาพนี้เป็นตัวอักษร รวมถึงตัวเลขและสัญลักษณ์"
            )
            print("Extracted text:")
            print(text)
        except Exception as e:
            print(f"Error: {e}")
    else:
        print(f"Image file '{image_path}' not found")


def example_batch_processing():
    """Process multiple images"""
    print("\n=== Batch Processing Example ===\n")

    ocr = ThaiOCR()

    # รายการไฟล์ที่จะประมวลผล
    image_files = ["image1.png", "image2.jpg", "image3.png"]

    for image_file in image_files:
        if Path(image_file).exists():
            try:
                print(f"\nProcessing: {image_file}")
                text = ocr.extract_text(image_file)

                # บันทึกผลลัพธ์ลงไฟล์
                output_file = Path(image_file).stem + "_output.txt"
                Path(output_file).write_text(text, encoding='utf-8')
                print(f"Saved to: {output_file}")

            except Exception as e:
                print(f"Error processing {image_file}: {e}")
        else:
            print(f"File not found: {image_file}")


def example_error_handling():
    """Demonstrate error handling"""
    print("\n=== Error Handling Example ===\n")

    ocr = ThaiOCR()

    # ตัวอย่างการจัดการ error ต่างๆ
    test_cases = [
        ("nonexistent.png", "File not found"),
        ("test.txt", "Invalid image format"),
    ]

    for image_path, description in test_cases:
        print(f"\nTesting: {description}")
        try:
            text = ocr.extract_text(image_path)
            print(f"Success: {text[:50]}...")
        except FileNotFoundError as e:
            print(f"FileNotFoundError: {e}")
        except ValueError as e:
            print(f"ValueError: {e}")
        except Exception as e:
            print(f"Exception: {e}")


def example_save_to_file():
    """Save OCR result to file"""
    print("\n=== Save to File Example ===\n")

    ocr = ThaiOCR()
    image_path = "receipt.png"
    output_path = "extracted_text.txt"

    if Path(image_path).exists():
        try:
            text = ocr.extract_text(image_path)

            # บันทึกลงไฟล์
            Path(output_path).write_text(text, encoding='utf-8')
            print(f"Text extracted and saved to: {output_path}")
            print(f"\nPreview:")
            print(text[:200])

        except Exception as e:
            print(f"Error: {e}")
    else:
        print(f"Image file '{image_path}' not found")


if __name__ == "__main__":
    print("Thai OCR Examples")
    print("=" * 60)

    # รัน examples
    example_basic()

    # Uncomment เพื่อทดสอบ examples อื่นๆ
    # example_custom_prompt()
    # example_batch_processing()
    # example_error_handling()
    # example_save_to_file()

    print("\n" + "=" * 60)
    print("Note: Make sure to have image files in the current directory")
    print("and Ollama is running with the Typhoon OCR model loaded")
