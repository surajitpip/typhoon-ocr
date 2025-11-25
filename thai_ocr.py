#!/usr/bin/env python3
"""
Thai OCR Script using Ollama with Typhoon OCR model
"""

import base64
import sys
import argparse
from pathlib import Path
from typing import Optional

try:
    import ollama
except ImportError:
    print("Error: ollama package not installed. Run: pip install ollama")
    sys.exit(1)

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow package not installed. Run: pip install Pillow")
    sys.exit(1)


class ThaiOCR:
    """Thai OCR using Ollama and Typhoon OCR model"""

    def __init__(self, model_name: str = "scb10x/typhoon-ocr1.5-3b"):
        """
        Initialize Thai OCR

        Args:
            model_name: Ollama model name (default: scb10x/typhoon-ocr1.5-3b)
        """
        self.model_name = model_name

    def image_to_base64(self, image_path: str) -> str:
        """
        Convert image file to base64 string

        Args:
            image_path: Path to image file

        Returns:
            Base64 encoded string of the image

        Raises:
            FileNotFoundError: If image file doesn't exist
            Exception: If image cannot be opened or converted
        """
        path = Path(image_path)

        if not path.exists():
            raise FileNotFoundError(f"Image file not found: {image_path}")

        if not path.suffix.lower() in ['.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff']:
            raise ValueError(f"Unsupported image format: {path.suffix}")

        try:
            # Verify image can be opened
            with Image.open(path) as img:
                img.verify()

            # Read and encode image
            with open(path, 'rb') as image_file:
                encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
                return encoded_string
        except Exception as e:
            raise Exception(f"Failed to process image: {str(e)}")

    def extract_text(self, image_path: str, prompt: str = "Extract all Thai text from this image.") -> str:
        """
        Extract Thai text from image using Ollama

        Args:
            image_path: Path to image file
            prompt: Custom prompt for OCR (optional)

        Returns:
            Extracted Thai text

        Raises:
            Exception: If Ollama is not running or model fails
        """
        try:
            # Convert image to base64
            print(f"Processing image: {image_path}")
            base64_image = self.image_to_base64(image_path)

            # Call Ollama API
            print(f"Calling Ollama with model: {self.model_name}")
            response = ollama.chat(
                model=self.model_name,
                messages=[{
                    'role': 'user',
                    'content': prompt,
                    'images': [base64_image]
                }]
            )

            # Extract text from response
            extracted_text = response['message']['content']
            return extracted_text

        except ollama.ResponseError as e:
            if "model not found" in str(e).lower():
                raise Exception(
                    f"Model '{self.model_name}' not found. "
                    f"Please pull the model first: ollama pull {self.model_name}"
                )
            else:
                raise Exception(f"Ollama API error: {str(e)}")

        except Exception as e:
            if "connection" in str(e).lower() or "refused" in str(e).lower():
                raise Exception(
                    "Cannot connect to Ollama. Please ensure Ollama is running.\n"
                    "Start Ollama with: ollama serve"
                )
            raise Exception(f"OCR failed: {str(e)}")


def main():
    """Main function to run Thai OCR from command line"""
    parser = argparse.ArgumentParser(
        description='Thai OCR using Ollama with Typhoon OCR model',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s image.png
  %(prog)s photo.jpg --model scb10x/typhoon-ocr1.5-3b
  %(prog)s document.png --prompt "แปลงข้อความในภาพเป็นตัวอักษร"
        """
    )

    parser.add_argument(
        'image',
        help='Path to image file (PNG, JPG, etc.)'
    )

    parser.add_argument(
        '--model',
        default='scb10x/typhoon-ocr1.5-3b',
        help='Ollama model name (default: scb10x/typhoon-ocr1.5-3b)'
    )

    parser.add_argument(
        '--prompt',
        default='Extract all Thai text from this image.',
        help='Custom prompt for OCR'
    )

    parser.add_argument(
        '--output',
        '-o',
        help='Output file path (optional, prints to stdout if not specified)'
    )

    args = parser.parse_args()

    try:
        # Initialize OCR
        ocr = ThaiOCR(model_name=args.model)

        # Extract text
        text = ocr.extract_text(args.image, prompt=args.prompt)

        # Output result
        print("\n" + "="*50)
        print("Extracted Text:")
        print("="*50)
        print(text)
        print("="*50)

        # Save to file if specified
        if args.output:
            output_path = Path(args.output)
            output_path.write_text(text, encoding='utf-8')
            print(f"\nText saved to: {args.output}")

        return 0

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        return 130

    except Exception as e:
        print(f"\nError: {str(e)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
