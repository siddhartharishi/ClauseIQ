import json
from pathlib import Path

from backend.app.services.contract_extractor import contract_extractor


PROJECT_ROOT = Path(__file__).resolve().parents[2]

EXTRACTED_DIR = PROJECT_ROOT / "data" / "processed" / "extracted"


def main():
    files = list(EXTRACTED_DIR.glob("*.json"))

    if not files:
        raise FileNotFoundError("No extracted contract files found.")

    file_path = files[0]

    with open(file_path, "r", encoding="utf-8") as f:
        document = json.load(f)

    pages = document["pages"]

    result = contract_extractor.extract(
        document_id=file_path.stem,
        document_name=file_path.name,
        pages=pages,
    )

    print("\nCONTRACT EXTRACTION RESULTS\n")
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()