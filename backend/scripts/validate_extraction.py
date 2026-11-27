import sys
import json
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))


GROUND_TRUTH_PATH = Path(
    "data/ground_truth/extraction_labels/contract_001.json"
)

EXTRACTED_DIR = Path("data/processed/extracted")


def normalize_text(text: str) -> str:
    """
    Normalize whitespace and casing for text comparison.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9]", " ", text)
    return text


def validate_contract():
    with open(GROUND_TRUTH_PATH, encoding="utf-8") as file:
        ground_truth = json.load(file)

    filename = Path(ground_truth["filename"]).stem
    extracted_path = EXTRACTED_DIR / f"{filename}.json"

    if not extracted_path.exists():
        raise FileNotFoundError(
            f"Extracted document not found: {extracted_path}"
        )

    with open(extracted_path, encoding="utf-8") as file:
        extracted_document = json.load(file)

    # Combine page text while preserving the page boundaries
    full_text = "\n".join(
        page["text"] for page in extracted_document["pages"]
    )

    normalized_document = normalize_text(full_text)

    total_answers = 0
    matched_answers = 0
    missing_answers = []

    for annotation in ground_truth["annotations"]:
        for answer in annotation["answers"]:
            expected_text = answer["text"]

            total_answers += 1

            if normalize_text(expected_text) in normalized_document:
                matched_answers += 1
            else:
                missing_answers.append({
                    "category": annotation["category"],
                    "expected_text": expected_text
                })

    accuracy = (
        matched_answers / total_answers * 100
        if total_answers else 0
    )

    print("\n========== EXTRACTION VALIDATION ==========")
    print("Contract:", ground_truth["contract_title"])
    print("Total expected answers:", total_answers)
    print("Matched answers:", matched_answers)
    print("Missing answers:", len(missing_answers))
    print(f"Match percentage: {accuracy:.2f}%")

    if missing_answers:
        print("\n========== MISSING ANSWERS ==========")

        for item in missing_answers:
            print(f"\nCategory: {item['category']}")
            print(f"Expected text: {item['expected_text']}")

    else:
        print("\nAll expected answers were found!")


if __name__ == "__main__":
    validate_contract()