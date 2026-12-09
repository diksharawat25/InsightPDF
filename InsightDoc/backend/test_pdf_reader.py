from pdf_reader import extract_pdf


pdf_path = "../data/healthiq.pdf"

pages = extract_pdf(pdf_path)


print("Total Pages:", len(pages))

for page in pages:

    print("\n==============================")
    print("Page:", page["page_number"])

    print("\nNative Text:")
    print(page["native_text"][:300])

    print("\nNumber of Images:")
    print(len(page["images"]))

    for image in page["images"]:

        print("\n--- Image", image["image_number"], "---")

        print("Size:",
              image["width"],
              "x",
              image["height"])

        print("Format:",
              image["extension"])

        print("OCR Text:")
        print(image["ocr_text"][:200])

        print("OCR Confidence:",
              round(image["confidence"], 2))