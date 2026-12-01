from services.pdf_service import extract_text_from_pdf

def load_resume(pdf_path):
    return extract_text_from_pdf(pdf_path)