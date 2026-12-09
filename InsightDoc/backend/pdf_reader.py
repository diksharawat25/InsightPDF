import pymupdf
import pytesseract
from PIL import Image
import io


def calculate_ocr_confidence(image):
    """
    Calculate average OCR confidence for an image.
    """

    data = pytesseract.image_to_data(
        image,
        output_type=pytesseract.Output.DICT
    )

    confidence_values = []

    for index in range(len(data["text"])):

        text = data["text"][index].strip()
        confidence = float(data["conf"][index])

        if text and confidence >= 0:
            confidence_values.append(confidence)

    if not confidence_values:
        return 0.0

    return sum(confidence_values) / len(confidence_values)


def extract_image_text(image_bytes):
    """
    Extract OCR text and confidence from an image.
    """

    image = Image.open(io.BytesIO(image_bytes))

    ocr_text = pytesseract.image_to_string(image).strip()

    confidence = calculate_ocr_confidence(image)

    return {
        "ocr_text": ocr_text,
        "confidence": confidence
    }


def extract_page_images(page):
    """
    Extract embedded images from a PDF page
    and perform OCR on them.
    """

    images = page.get_images(full=True)

    extracted_images = []

    for index, image in enumerate(images):

        xref = image[0]

        image_data = page.parent.extract_image(xref)

        result = extract_image_text(
            image_data["image"]
        )

        extracted_images.append({
            "image_number": index + 1,
            "xref": xref,
            "width": image_data["width"],
            "height": image_data["height"],
            "extension": image_data["ext"],
            "ocr_text": result["ocr_text"],
            "confidence": result["confidence"]
        })

    return extracted_images


def extract_page(page):
    """
    Extract all useful information from one PDF page.
    """

    native_text = page.get_text().strip()

    images = extract_page_images(page)

    return {
        "native_text": native_text,
        "images": images
    }


def extract_pdf(pdf_path):
    """
    Extract text and image OCR data from the complete PDF.
    """

    doc = pymupdf.open(pdf_path)

    pages = []

    try:

        for page_number, page in enumerate(doc):

            page_data = extract_page(page)

            pages.append({
                "page_number": page_number + 1,
                **page_data
            })

    finally:

        doc.close()

    return pages