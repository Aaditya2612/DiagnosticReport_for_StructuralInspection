import fitz
import os


def extract_images_from_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    image_paths = []

    os.makedirs("thermal_images", exist_ok=True)

    for page_index in range(min(5, len(doc))):

        page = doc.load_page(page_index)

        images = page.get_images(full=True)

        for img_index, img in enumerate(images):

            xref = img[0]

            base_image = doc.extract_image(xref)

            image_bytes = base_image["image"]

            image_ext = base_image["ext"]

            image_name = f"thermal_images/page{page_index}_{img_index}.{image_ext}"

            with open(image_name, "wb") as f:
                f.write(image_bytes)

            image_paths.append(image_name)

    return image_paths
