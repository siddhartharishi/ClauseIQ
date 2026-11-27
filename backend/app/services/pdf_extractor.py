import pymupdf
from pathlib import Path


def extract_text_from_pdf(pdf_path: str) -> dict:
    """
    Extract text from a PDF while preserving page boundaries.

    Args:
        pdf_path: Path to the PDF file.

    Returns:
        A dictionary containing document metadata and page-wise text.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    pages = []

    with pymupdf.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

        result = {
            "filename": pdf_path.name,
            "total_pages": len(document),
            "pages": pages
        }

    return result