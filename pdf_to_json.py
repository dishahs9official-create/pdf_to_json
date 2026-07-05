"""
PDF to JSON Converter
Converts any PDF file into a structured JSON with page-level start_text and end_text.
"""

import sys
import json
import os
import argparse
import pdfplumber


def extract_page_text(page) -> str:
    """Extract and clean text from a single PDF page."""
    text = page.extract_text()
    if not text:
        return ""
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    return "\n".join(lines)


def get_start_text(full_text: str, max_chars: int = 120) -> str:
    """Get the beginning portion of a page's text."""
    return full_text[:max_chars]


def get_end_text(full_text: str, max_chars: int = 100) -> str:
    """Get the ending portion of a page's text."""
    return full_text[-max_chars:]


def pdf_to_json(input_pdf_path: str, output_json_path: str = None) -> dict:
    """
    Convert a PDF file to a structured JSON format.

    Args:
        input_pdf_path: Path to the input PDF file.
        output_json_path: Optional path to save the JSON output.
                          If None, saves next to the PDF with .json extension.

    Returns:
        The resulting JSON structure as a Python dict.
    """
    if not os.path.exists(input_pdf_path):
        raise FileNotFoundError(f"PDF file not found: {input_pdf_path}")

    if not input_pdf_path.lower().endswith(".pdf"):
        raise ValueError(f"File is not a PDF: {input_pdf_path}")

    pages_data = []

    with pdfplumber.open(input_pdf_path) as pdf:
        page_count = len(pdf.pages)

        for i, page in enumerate(pdf.pages):
            full_text = extract_page_text(page)

            if full_text:
                start_text = get_start_text(full_text)
                end_text = get_end_text(full_text)
            else:
                # Scanned/image-only page fallback
                start_text = "[Image or scanned page — no text layer found]"
                end_text = "[Image or scanned page — no text layer found]"

            pages_data.append({
                "page_number": i + 1,
                "start_text": start_text,
                "end_text": end_text
            })

    result = {
        "inputFilePath": input_pdf_path,
        "pageCount": page_count,
        "pages": pages_data
    }

    # Determine output path
    if output_json_path is None:
        base = os.path.splitext(input_pdf_path)[0]
        output_json_path = base + "_output.json"

    with open(output_json_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Done!")
    print(f"   Pages processed : {page_count}")
    print(f"   Output saved to : {output_json_path}\n")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Convert a PDF file to a structured JSON with page start/end text."
    )
    parser.add_argument(
        "input_pdf",
        help="Path to the input PDF file"
    )
    parser.add_argument(
        "-o", "--output",
        help="Path for the output JSON file (optional). "
             "Defaults to <pdf_name>_output.json in the same folder.",
        default=None
    )

    args = parser.parse_args()

    try:
        result = pdf_to_json(args.input_pdf, args.output)
        # Also print a preview to terminal
        preview = {
            "inputFilePath": result["inputFilePath"],
            "pageCount": result["pageCount"],
            "pages": result["pages"][:2]  # show first 2 pages in preview
        }
        print("--- JSON Preview (first 2 pages) ---")
        print(json.dumps(preview, indent=2, ensure_ascii=False))
        if result["pageCount"] > 2:
            print(f"  ... ({result['pageCount'] - 2} more pages in output file)")

    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
