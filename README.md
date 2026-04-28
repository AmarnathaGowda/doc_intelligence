# 📄 Document Intelligence Pipeline (CPU-Optimized)

## 🚀 Overview
This project is a **CPU-based document intelligence system** that extracts structured data from scanned PDFs such as insurance and loan documents.

### Key Capabilities
- OCR (image → text)
- Text cleaning
- Structured field extraction
- Validation layer
- Batch processing
- JSON output with metadata + raw text

---

# 🧠 Architecture

## Pipeline Flow
PDF → Image → OCR → Clean Text → Extract → Validate → JSON

---

# 📦 Modules

## 1. OCR Layer (PaddleOCR)
```python
from paddleocr import PaddleOCR

ocr = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=False)
result = ocr.ocr(image_path, cls=True)
```

### Notes
- CPU only
- First run loads model, later runs faster
- Image resized for performance

---

## 2. Text Cleaning
```python
def clean_lines(lines):
    cleaned = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()

        if line.lower().startswith("insured") and i + 1 < len(lines):
            cleaned.append(f"{line} {lines[i+1].strip()}")
            i += 2
        else:
            cleaned.append(line)
            i += 1

    return cleaned
```

### Purpose
- Merge broken OCR lines
- Normalize text

---

## 3. Extraction Layer

### Claim ID Extraction
```python
re.findall(r'\b\d{8,}\b', line)
```

### Phone Extraction
```python
re.findall(r'\b\d{3}[- ]\d{3}[- ]\d{4}\b', line)
```

### Address Logic
- Contains number
- Contains keywords (DRIVE, STREET, etc.)
- Excludes noise

---

## 4. Validation Layer
```python
def validate_claim_ids(data):
    return [d for d in data if len(d["value"]) >= 8]
```

### Purpose
- Remove incorrect matches
- Improve accuracy

---

## 5. Main Pipeline
```python
lines = run_ocr(image_path)
cleaned_lines = clean_lines(lines)
data = extract_all(cleaned_lines)
data = apply_validation(data)
final_output = build_final_output(cleaned_lines, data)
```

---

## 6. Batch Processing
```python
process_folder("input", "output")
```

### Flow
- Reads PDFs from input/
- Converts to images
- Runs full pipeline
- Saves JSON to output/

---

# 📊 Output Format

```json
{
  "document": {
    "source": "file.pdf",
    "page": 1
  },
  "extracted": {
    "claim_ids": [],
    "names": [],
    "phones": [],
    "addresses": []
  },
  "raw": {
    "text": "...",
    "lines": []
  }
}
```

---

# 🔥 Key Design Decisions

## Multi-value Extraction
Handles multiple claim IDs in a document.

## Metadata Included
Each field includes:
- line
- index
- confidence

## Raw Text Storage
Used for:
- Debugging
- Future AI processing

---

# ⚙️ CPU Optimization

- Image resizing
- Lightweight OCR model
- No GPU dependency

---

# 📂 Folder Structure

```
project/
│
├── input/
├── output/
├── images/
├── src/
│   ├── ocr_extract.py
│   ├── extractor.py
│   ├── text_cleaning.py
│   ├── validator.py
│   ├── pdf_to_image.py
```

---

# ⚠️ Limitations

- Address extraction is heuristic
- OCR errors possible
- No layout understanding

---

# 🚀 Future Improvements

- Add spaCy / NER
- Add LayoutLM
- Build FastAPI
- Add UI

---

# ✅ Conclusion

This is a **production-ready MVP** that:
- Works on CPU
- Extracts structured data
- Supports scaling

---

