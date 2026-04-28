from paddleocr import PaddleOCR
import cv2
import time
from tqdm import tqdm
from text_cleaning import clean_lines
from extractor import extract_all
import json
from datetime import datetime
import os
from pdf2image import convert_from_path
from validator import apply_validation


def preprocess_image(image_path):
    img = cv2.imread(image_path)

    height, width = img.shape[:2]
    print(f"🧠 Image Size: {width}x{height}")

    if width > 1200:
        scale = 1200 / width
        img = cv2.resize(img, None, fx=scale, fy=scale)
        print("⚡ Image resized")

    temp_path = "temp_resized.png"
    cv2.imwrite(temp_path, img)

    return temp_path


def run_ocr(image_path):
    print("🚀 Initializing OCR...")
    start = time.time()

    ocr = PaddleOCR(
        use_angle_cls=True,
        lang='en',
        use_gpu=False
    )

    print(f"✅ Model ready in {time.time() - start:.2f}s")

    image_path = preprocess_image(image_path)

    print("📄 Running OCR...")
    start = time.time()

    result = ocr.ocr(image_path, cls=True)

    print(f"✅ OCR done in {time.time() - start:.2f}s")

    extracted_lines = []

    print("🔍 Extracting text...")

    for line in tqdm(result[0], desc="Lines"):
        text = line[1][0]
        conf = line[1][1]

        if conf > 0.5:
            extracted_lines.append(text)

    print(f"✅ Total lines: {len(extracted_lines)}")

    return extracted_lines

def build_final_output(cleaned_lines, extracted_data):
    return {
        "document": {
            "source": "sample.pdf",
            "page": 1,
            "processed_at": datetime.now().isoformat()
        },
        "extracted": extracted_data,
        "raw": {
            "text": "\n".join(cleaned_lines),
            "lines": cleaned_lines
        }
    }

def pdf_to_images(pdf_path, output_folder="images"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    images = convert_from_path(pdf_path, dpi=300)

    image_paths = []

    for i, image in enumerate(images):
        image_path = os.path.join(output_folder, f"{os.path.basename(pdf_path)}_page_{i+1}.png")
        image.save(image_path, "PNG")
        image_paths.append(image_path)

    return image_paths

def process_pdf(pdf_path):
    print(f"\n📄 Processing: {pdf_path}")

    image_paths = pdf_to_images(pdf_path)

    all_pages_data = []

    for page_num, image_path in enumerate(image_paths, start=1):
        print(f"\n➡️ Page {page_num}")

        lines = run_ocr(image_path)
        cleaned_lines = clean_lines(lines)
        data = extract_all(cleaned_lines)
        data = apply_validation(data)

        page_output = build_final_output(cleaned_lines, data)

        page_output["document"]["source"] = os.path.basename(pdf_path)
        page_output["document"]["page"] = page_num

        all_pages_data.append(page_output)

    return all_pages_data

def process_folder(input_folder="input", output_folder="output"):
    import shutil
    import os

    # 🔥 Clean images folder before processing
    if os.path.exists("images"):
        shutil.rmtree("images")

    # Recreate images folder
    os.makedirs("images", exist_ok=True)

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    files = [f for f in os.listdir(input_folder) if f.endswith(".pdf")]

    print(f"\n📂 Found {len(files)} PDF files")

    for file in files:
        pdf_path = os.path.join(input_folder, file)

        result = process_pdf(pdf_path)

        output_path = os.path.join(output_folder, file.replace(".pdf", ".json"))

        import json
        with open(output_path, "w") as f:
            json.dump(result, f, indent=2)

        print(f"✅ Saved: {output_path}")

if __name__ == "__main__":

    print("🚀 Starting batch processing...\n")

    process_folder("input", "output")

    print("\n✅ Done")