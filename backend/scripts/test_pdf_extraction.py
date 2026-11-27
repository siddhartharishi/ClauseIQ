import sys
from pathlib import Path
import json

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from backend.app.services.pdf_extractor import extract_text_from_pdf


PDF_PATH = (
    "data/raw/cuad/selected/"
    "AgapeAtpCorp_20191202_10-KA_EX-10.1_11911128_EX-10.1_Supply Agreement.pdf"
)

result = extract_text_from_pdf(PDF_PATH)

print("Filename:", result["filename"])
print("Total pages:", result["total_pages"])

for page in result["pages"][:2]:
    print(f"\n--- PAGE {page['page_number']} ---")
    print(page["text"][:1000])

output_path = "data/processed/agape_extracted.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(result, file, indent=4, ensure_ascii=False)

print("\nSaved extracted text to:", output_path)