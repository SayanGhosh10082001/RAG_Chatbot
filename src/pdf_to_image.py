import fitz
import os

pdf_path = "data/pdfs/sample.pdf"
output_folder = "data/page_images"

os.makedirs(output_folder, exist_ok=True)

pdf = fitz.open(pdf_path)

for page_num in range(len(pdf)):
    page = pdf[page_num]

    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

    image_path = os.path.join(
        output_folder,
        f"page_{page_num + 1}.png"
    )

    pix.save(image_path)

    print(f"Saved {image_path}")

pdf.close()