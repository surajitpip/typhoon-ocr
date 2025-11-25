#!/usr/bin/env python3
"""
Batch OCR processing for multiple images
Process all images in a directory and save results
"""

import sys
import time
from pathlib import Path
from typing import List
import argparse

from thai_ocr import ThaiOCR


def process_batch(
    input_dir: str,
    output_dir: str,
    pattern: str = "*.jpg",
    model_name: str = "scb10x/typhoon-ocr1.5-3b"
):
    """
    Process all images in a directory

    Args:
        input_dir: Input directory containing images
        output_dir: Output directory for text files
        pattern: File pattern to match (default: *.jpg)
        model_name: Ollama model name
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)

    if not input_path.exists():
        print(f"Error: Input directory '{input_dir}' not found")
        return False

    # Create output directory if not exists
    output_path.mkdir(parents=True, exist_ok=True)

    # Get all image files
    image_files = sorted(input_path.glob(pattern))

    if not image_files:
        print(f"Error: No files matching '{pattern}' found in '{input_dir}'")
        return False

    print(f"Found {len(image_files)} images to process")
    print(f"Output directory: {output_path}")
    print("=" * 60)

    # Initialize OCR
    ocr = ThaiOCR(model_name=model_name)

    # Process each image
    success_count = 0
    failed_files = []

    for idx, image_file in enumerate(image_files, 1):
        try:
            print(f"\n[{idx}/{len(image_files)}] Processing: {image_file.name}")
            start_time = time.time()

            # Extract text
            text = ocr.extract_text(str(image_file))

            # Save to output file
            output_file = output_path / f"{image_file.stem}.txt"
            output_file.write_text(text, encoding='utf-8')

            elapsed = time.time() - start_time
            print(f"✓ Success! Saved to: {output_file.name} ({elapsed:.1f}s)")
            print(f"  Preview: {text[:100].replace(chr(10), ' ')}...")

            success_count += 1

        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user")
            print(f"Processed {success_count}/{len(image_files)} files")
            return False

        except Exception as e:
            print(f"✗ Failed: {str(e)}")
            failed_files.append((image_file.name, str(e)))

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total files: {len(image_files)}")
    print(f"Successful: {success_count}")
    print(f"Failed: {len(failed_files)}")

    if failed_files:
        print("\nFailed files:")
        for filename, error in failed_files:
            print(f"  - {filename}: {error}")

    return len(failed_files) == 0


def merge_results(output_dir: str, merged_file: str = "merged_output.txt"):
    """
    Merge all text files into one file

    Args:
        output_dir: Directory containing text files
        merged_file: Output merged file name
    """
    output_path = Path(output_dir)

    if not output_path.exists():
        print(f"Error: Output directory '{output_dir}' not found")
        return False

    # Get all text files sorted by name
    text_files = sorted(output_path.glob("page-*.txt"))

    if not text_files:
        print(f"Error: No text files found in '{output_dir}'")
        return False

    print(f"Merging {len(text_files)} files...")

    merged_path = output_path / merged_file

    with merged_path.open('w', encoding='utf-8') as outfile:
        for idx, text_file in enumerate(text_files, 1):
            print(f"  Adding: {text_file.name}")

            # Add page separator
            if idx > 1:
                outfile.write("\n\n" + "="*60 + "\n")
                outfile.write(f"PAGE {idx}\n")
                outfile.write("="*60 + "\n\n")
            else:
                outfile.write(f"PAGE {idx}\n")
                outfile.write("="*60 + "\n\n")

            # Add content
            content = text_file.read_text(encoding='utf-8')
            outfile.write(content)

    print(f"\n✓ Merged file created: {merged_path}")
    print(f"  Total size: {merged_path.stat().st_size / 1024:.1f} KB")

    return True


def main():
    parser = argparse.ArgumentParser(
        description='Batch OCR processing for Thai documents',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s PR_Thai_Law_2541 output
  %(prog)s input_folder output_folder --pattern "*.png"
  %(prog)s input_folder output_folder --merge
        """
    )

    parser.add_argument(
        'input_dir',
        help='Input directory containing images'
    )

    parser.add_argument(
        'output_dir',
        help='Output directory for text files'
    )

    parser.add_argument(
        '--pattern',
        default='*.jpg',
        help='File pattern to match (default: *.jpg)'
    )

    parser.add_argument(
        '--model',
        default='scb10x/typhoon-ocr1.5-3b',
        help='Ollama model name'
    )

    parser.add_argument(
        '--merge',
        action='store_true',
        help='Merge all results into one file after processing'
    )

    parser.add_argument(
        '--merge-only',
        action='store_true',
        help='Only merge existing text files (skip OCR processing)'
    )

    args = parser.parse_args()

    try:
        if args.merge_only:
            # Only merge existing files
            success = merge_results(args.output_dir)
        else:
            # Process OCR
            success = process_batch(
                args.input_dir,
                args.output_dir,
                args.pattern,
                args.model
            )

            # Merge if requested
            if success and args.merge:
                print("\n" + "="*60)
                merge_results(args.output_dir)

        return 0 if success else 1

    except KeyboardInterrupt:
        print("\n\nOperation cancelled")
        return 130

    except Exception as e:
        print(f"\nError: {str(e)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
