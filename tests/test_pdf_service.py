import fitz
import pytest

from services.pdf_service import extract_text_from_pdf


def test_extract_text_from_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    document = fitz.open()
    page = document.new_page()
    page.insert_text((50, 50), "Python Developer Resume")
    document.save(pdf_path)
    document.close()

    result = extract_text_from_pdf(pdf_path)

    assert "Python Developer Resume" in result


def test_invalid_pdf():
    with pytest.raises(ValueError):
        extract_text_from_pdf("missing_file.pdf")