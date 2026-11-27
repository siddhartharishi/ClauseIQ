import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from backend.app.services.pdf_extractor import extract_text_from_pdf


PDF_DIR = Path("data/raw/cuad/selected")
OUTPUT_DIR = Path("data/processed/extracted")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    pdf_files = sorted(PDF_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found.")
        return

    successful = 0
    failed = 0

    total_pages = 0
    total_characters = 0

    print(f"Found {len(pdf_files)} PDF files.\n")

    for index, pdf_path in enumerate(pdf_files, start=1):
        print(f"[{index}/{len(pdf_files)}] Processing: {pdf_path.name}")

        try:
            result = extract_text_from_pdf(str(pdf_path))

            output_file = OUTPUT_DIR / f"{pdf_path.stem}.json"

            with open(output_file, "w", encoding="utf-8") as file:
                json.dump(result, file, indent=4, ensure_ascii=False)

            document_pages = result["total_pages"]

            document_characters = sum(
                len(page["text"]) for page in result["pages"]
            )

            total_pages += document_pages
            total_characters += document_characters

            successful += 1

            print(f"  Pages: {document_pages}")
            print(f"  Characters: {document_characters}")
            print(f"  Saved: {output_file}\n")

        except Exception as error:
            failed += 1
            print(f"  ERROR: {error}\n")

    print("\n========== BATCH EXTRACTION SUMMARY ==========")
    print("Total PDFs:", len(pdf_files))
    print("Successful:", successful)
    print("Failed:", failed)
    print("Total pages:", total_pages)
    print("Total characters:", total_characters)
    print("Output directory:", OUTPUT_DIR)


if __name__ == "__main__":
    main()