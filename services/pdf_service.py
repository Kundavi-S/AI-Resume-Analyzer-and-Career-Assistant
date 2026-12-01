
import fitz

def extract_text_from_pdf(pdf_path):
    text_parts = []

    try:
        document = fitz.open(pdf_path)

        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text("text")

            if page_text.strip():
                text_parts.append(
                    f"\n--- Page {page_number} ---\n{page_text}"
                )

        document.close()

    except Exception as error:
        raise ValueError(f"Could not read PDF: {error}")

    extracted_text = "\n".join(text_parts).strip()

    if not extracted_text:
        raise ValueError(
            "No readable text found. This PDF may be scanned or image-only."
        )

    return extracted_text