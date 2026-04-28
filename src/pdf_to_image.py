from pdf2image import convert_from_path
import os


def pdf_to_images(pdf_path, output_folder="images"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    images = convert_from_path(pdf_path, dpi=300)

    image_paths = []

    for i, image in enumerate(images):
        image_path = os.path.join(output_folder, f"page_{i+1}.png")
        image.save(image_path, "PNG")
        image_paths.append(image_path)

    return image_paths


if __name__ == "__main__":
    pdf_path = "input/sample.pdf"  # change this
    paths = pdf_to_images(pdf_path)

    print("Converted images:")
    for p in paths:
        print(p)