# PDF to JSON Converter

Converts any PDF file into a structured JSON file with per-page `start_text` and `end_text`, matching the format:

```json
{
  "inputFilePath": "<path/to/file.pdf>",
  "pageCount": 4,
  "pages": [
    {
      "page_number": 1,
      "start_text": "First ~120 characters of the page...",
      "end_text": "...last ~100 characters of the page"
    }
  ]
}
```

---

## Setup

### 1. Install Python (3.8+)

Make sure Python is installed: https://www.python.org/downloads/

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Basic (output saved next to the PDF)

```bash
python pdf_to_json.py path/to/your/file.pdf
```

### Custom output path

```bash
python pdf_to_json.py path/to/your/file.pdf -o path/to/output.json
```

### Examples

```bash
# Convert a PDF in the same folder
python pdf_to_json.py Premblem.pdf

# Convert and save JSON to a specific location
python pdf_to_json.py Premblem.pdf -o results/Premblem_output.json

# Use a full path
python pdf_to_json.py "C:/Users/You/Documents/myfile.pdf"
```

---

## Output

- A `.json` file is saved at the specified (or auto-generated) path.
- A preview of the first 2 pages is printed to the terminal.

---

## Notes

- Works with text-based PDFs.
- For scanned/image-only pages, a placeholder message is included instead of text.
- `start_text`: first ~120 characters of the page content.
- `end_text`: last ~100 characters of the page content.
